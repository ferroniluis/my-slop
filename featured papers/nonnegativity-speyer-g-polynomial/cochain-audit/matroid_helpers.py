"""Matroid enumeration and exact arithmetic for the cochain checks.

Ground elements are single bits. A matroid is represented by its ranks in
subset-mask order. Polynomial coefficients run from degree zero upwards.
"""

from functools import lru_cache
from itertools import permutations
from math import comb, lcm, prod


def elements(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1


def matroids(n):
    for rank in range(n + 1):
        bases = [s for s in range(1 << n) if s.bit_count() == rank]
        bit = {s: 1 << i for i, s in enumerate(bases)}

        # For each pair of prospective bases x,y, impose exchange in BOTH
        # directions. With a in x-y, a witness for x-a+b must be selected.
        # Store each constraint under the later base in the pair.
        constraints = [[] for _ in bases]
        for i, x in enumerate(bases):
            for y in bases[:i]:
                if (x & ~y).bit_count() <= 1:
                    continue
                for first, second in [(x, y), (y, x)]:
                    for a in elements(first & ~second):
                        witnesses = sum(
                            bit[first ^ a ^ b] for b in elements(second & ~first)
                        )
                        constraints[i].append((bit[y], witnesses))

        for family in range(1, 1 << len(bases)):
            for chosen in elements(family):
                checks = constraints[chosen.bit_length() - 1]
                if any(family & other and not family & w for other, w in checks):
                    break
            else:
                selected = [x for x in bases if bit[x] & family]
                yield tuple(
                    max((s & x).bit_count() for x in selected) for s in range(1 << n)
                )


def connected(ranks):
    ground = len(ranks) - 1
    return all(
        ranks[s] + ranks[ground ^ s] > ranks[ground] for s in range(1, ground)
    )


def uniform_g(r, n):
    return [0] + [comb(n-i-1, r-i) * comb(n-r-1, i-1) for i in range(1, r+1)]


def paving_g(M):
    """Independent evaluation via Ferroni-Schroeter 9.16, 9.17, 9.18.

    A connected matroid on 2 to 7 elements has rank or corank at most
    three. Dualize to the smaller rank and keep one label per parallel
    class. In rank three every simple matroid is paving.
    """
    top = len(M)-1
    n = top.bit_count()
    rank = M[top]
    if 2*rank > n:
        M = tuple(s.bit_count() - rank + M[top ^ s] for s in range(top+1))
    r = M[top]
    assert 1 <= r <= 3
    if r == 1:  # no simplification to a single coloop
        return (0, 1) + (0,) * (rank-1)
    representatives = 0
    for i in elements(top):
        if all(M[i | j] == 2 for j in elements(representatives)):
            representatives |= i
    size = representatives.bit_count()
    assert size > r
    g = uniform_g(r, size)
    if r == 3:
        for line in range(top+1):
            h = line.bit_count()
            if line & ~representatives or h < 3 or M[line] != 2:
                continue
            if all(M[line | i] == 3 for i in elements(representatives ^ line)):
                a, b = uniform_g(3, h+1), [0] + uniform_g(2, h)
                g = [x-y-z for x, y, z in zip(g, a, b)]
    return tuple(g) + (0,) * (rank-r)


@lru_cache(None)
def localization_table(n):
    # At a descending permutation p, specialize the distinct weights z_j=j.
    # The tangent Euler class is the product of successive differences.
    table = []
    for p in permutations(range(n)):
        denominator = prod(a - b for a, b in zip(p, p[1:]))
        prefix = 0
        steps = []
        for j in p:
            prefix |= 1 << j
            steps.append((prefix, j))
        table.append((steps, denominator))
    common = lcm(*(abs(d) for _, d in table))
    return common, [(steps, common // d) for steps, d in table]
