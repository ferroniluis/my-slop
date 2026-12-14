"""Finite tests for Gupta, section 5. Run with Python 3.10+ and no dependencies.

Enumerate labelled matroids by checking all nonempty equicardinal basis
families against the exchange axiom. Evaluate the stated Chow integrals by
exact localization on the braid fan. Compare the diagonal with a second
calculation by duality, simplification and the paving formula. These finite
tests do not verify the general positivity argument.

Ground elements are single bits. A matroid is its tuple of ranks in subset
mask order. A polynomial is a tuple in increasing powers of t, padded to
the specified degree. The counts of steps are for marked deletions (M,e),
without quotienting by relabellings. Separate contraction counts would be
redundant by duality.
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


def principal_extension(deletion, contraction):
    # The flats of N spanning e in M form an upper set. It is principal
    # precisely when their intersection also spans e. With e a nonloop,
    # e is spanned by S iff r_{M/e}(S) < r_N(S). Here e is not a coloop.
    ground = len(deletion) - 1
    flat = ground
    for s, rank in enumerate(deletion):
        if contraction[s] < rank and all(
            deletion[s | i] > rank for i in elements(ground ^ s)
        ):
            flat &= s
    return contraction[flat] < deletion[flat]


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


@lru_cache(None)
def mixed(A, N):
    """D(A,P_N;t), where P_N is the base polytope of the dual of N.

    Write a for rk(A). After c_top(Q_A) only Chow degree a-1 remains.
    For the greedy bases I of A and J of N on a permutation p, use

        c_top(Q_A) = product of -z_j for j outside I,
        R_N(s) = product of (1-s z_j) for j outside J / (1-s z_last),
        c_t(V_A) = product of (1+t z_j) for j in I.

    Multiply the coefficient of t^i by [s^(a-1-i)] R_N and the top
    class, then sum over permutations with the localization denominators.
    """
    assert len(A) == len(N)
    n = len(A).bit_length() - 1
    a = A[-1]
    if a == 0:
        return (0,)
    out = [0] * (a + 1)
    common, table = localization_table(n)
    for steps, weight in table:
        previous_a = previous_n = 0
        R = [1] + [0] * (a - 1)
        V = [1] + [0] * (a - 1)
        for mask, j in steps:
            if A[mask] == previous_a:
                weight *= -j
                if not weight:
                    break
            else:
                previous_a += 1
                for i in range(a - 1, 0, -1):
                    V[i] += V[i - 1] * j
            if N[mask] == previous_n:
                for i in range(a - 1, 0, -1):
                    R[i] -= R[i - 1] * j
            else:
                previous_n += 1
        if weight:
            for i in range(1, a):
                R[i] += R[i - 1] * steps[-1][1]
            for i in range(a):
                out[i] += weight * R[a - 1 - i] * V[i]
    assert all(x % common == 0 for x in out)
    return tuple(x // common for x in out)


def check_size(n):
    total = nconnected = steps = principal = 0
    for M in matroids(n):
        total += 1
        if not connected(M):
            continue
        nconnected += 1
        Z_M = mixed(M, M)
        g = Z_M[::-1]
        assert g == paving_g(M), (M, g, paving_g(M))
        assert g[0] == 0 and all(x >= 0 for x in g)
        beta = (-1) ** M[-1] * sum(
            (-1) ** s.bit_count() * rank for s, rank in enumerate(M)
        )
        assert g[1] == beta
        if n < 3:
            continue
        for e in elements((1 << n) - 1):
            # For these connected M, e is neither a loop nor a coloop.
            N = tuple(x for s, x in enumerate(M) if not s & e)
            if not connected(N):
                continue
            A = tuple(x - 1 for s, x in enumerate(M) if s & e)
            assert A[-1] + 1 == N[-1] == M[-1]
            steps += 1
            Z_N = mixed(N, N)
            D = mixed(A, N)
            assert all(x >= 0 for x in D)
            assert tuple(a - b for a, b in zip(Z_M, Z_N)) == tuple(
                a + b for a, b in zip((0,) + D, D + (0,))
            )
            if connected(A) and principal_extension(N, A):
                principal += 1
                g_N = Z_N[::-1]
                g_A = mixed(A, A)[::-1] + (0,)
                assert all(a >= b + c for a, b, c in zip(g, g_N, g_A))
    return total, nconnected, steps, principal


def check_planes():
    # Columns 1 through 7 in binary notation. Relaxing {3,5,6} gives
    # the rational non-Fano configuration in check_gupta_local.py.
    lines = {1 << (i-1) | 1 << (j-1) | 1 << ((i ^ j)-1)
             for i in range(1, 8) for j in range(1, i)}
    for name, excluded, expected in [
        ("Fano", lines, (0, 3, 5, 3)),
        ("non-Fano", lines - {0b0110100}, (0, 4, 6, 3)),
    ]:
        ranks = tuple(2 if s in excluded else min(3, s.bit_count()) for s in range(128))
        assert connected(ranks)
        assert mixed(ranks, ranks)[::-1] == paving_g(ranks) == expected
        print(name, expected)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are enabled.")
    print("n  matroids  connected  deletions  principal")
    rows = []
    for size in range(2, 7):
        row = check_size(size)
        rows.append(row)
        print(size, *row, flush=True)
    print("Total", *(sum(col) for col in zip(*rows)))
    check_planes()
