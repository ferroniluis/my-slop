#!/usr/bin/env python3
"""Finite check of Gupta, (3.7) and Lemma 4.3, on the braid fan.

Run with Python 3.9+ (standard library only). Add --permuted for a second
choice of translations. The default tests v[i,a] = 3**(i*n+a), with i,a
indexed from zero. The test uses all cones rho and all ordered k-tuples
of orbit-closure structure sheaf classes. The finite computations test
the displacement identity, not the chamber positivity assertion.

The left side is computed by K-theoretic fixed-point localization. The
right side is computed by intersecting translated cones using integer
difference constraints, then multiplying single-class weights. No
degeneration of the diagonal or subdivision argument enters the test.
"""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod
from random import Random


def braid_fan(n):
    # A cone is the chain of nonempty proper prefix sets, as bit masks.
    flags = {}
    for p in permutations(range(n)):
        flag = tuple(sum(1 << j for j in p[:a]) for a in range(1, n))
        flags[flag] = p
    cones = sorted({t for f in flags for r in range(n) for t in combinations(f, r)})
    return flags, cones


def localization(n, flags, cones):
    """Return chi(product of structure sheaf classes) on the smooth toric X.

    A cone t contributes the Koszul product of (1 - O(-D_s)) over its
    rays s. At a fixed point corresponding to flag f, the product vanishes
    unless t is a face of f. Set the one-parameter subgroup coordinates to
    0,1,...,n-1. The tangent weight for the jth prefix at f is the
    difference z = p[j]-p[j+1]. Take the constant Laurent coefficient of

        product over s in f of (1-exp(-z_s*h))**(multiplicity(s)-1).

    One inverse factor per ray comes from the fixed-point denominator.
    """
    d = n - 1
    cone_set = set(cones)
    if not 1 <= d <= 4:
        raise ValueError("The fixed-point series cover dimensions 1 to 4.")

    @lru_cache(None)
    def chi(rays):
        if len(rays) > d:
            return 0  # order at least len(rays)-d at every fixed point
        distinct = tuple(sorted(set(rays)))
        if distinct not in cone_set:
            return 0  # no common fixed point
        if distinct == rays:
            # Distinct compatible divisors cut out one smooth complete
            # toric orbit closure. Its structure sheaf has chi = 1.
            return 1
        e = d - len(rays)
        answer = 0
        for flag, p in flags.items():
            if not set(distinct).issubset(flag):
                continue
            terms = [1]
            for j, s in enumerate(flag):
                z = p[j] - p[j + 1]
                # h/(1-exp(-z*h)) and (1-exp(-z*h))/h
                inv = [Fraction(1, z), Fraction(1, 2), Fraction(z, 12),
                       0, Fraction(-z**3, 720)]
                num = [z, Fraction(-z*z, 2), Fraction(z**3, 6),
                       Fraction(-z**4, 24), Fraction(z**5, 120)]
                for factor in [inv] + [num] * rays.count(s):
                    terms = [sum(c * factor[b-a] for a, c in enumerate(terms[:b+1]))
                             for b in range(e+1)]
            answer += terms[e]
        if int(answer) != answer:
            raise ArithmeticError((rays, answer))
        return int(answer)

    def evaluate(ts):
        return chi(tuple(sorted(s for t in ts for s in t)))

    return evaluate


def translated_cells(n, k, cones, permuted):
    """Yield every feasible intersection, with its measured dimension.

    For a cone t, impose x_a - x_b >= v[i,a] - v[i,b] for a preceding
    or tied with b. For each partial tuple close the bounds by longest
    paths. A positive cycle rules out all extensions. Zero-weight cycles
    force ties and determine the dimension of the affine hull. Distinct
    powers of 3 ensure every zero-weight simple cycle is monochromatic,
    since coefficients of the powers along a simple cycle are in {-1,0,1}.
    We also check the expected dimension and simultaneous relative
    interior conditions directly, with no pruning by expected dimension.
    """
    E = range(n)
    exponents = list(range(n*k))
    if permuted:
        exponents = Random(4242).sample(exponents, len(exponents))
    shifts = [[3**exponents[i*n+a] for a in E] for i in range(k)]
    block = {t: [sum(not (s & (1 << a)) for s in t) for a in E] for t in cones}
    edges = {(i, t): [(a, b, v[a]-v[b]) for a in E for b in E
                      if a != b and block[t][a] <= block[t][b]]
             for i, v in enumerate(shifts) for t in cones}

    def extend(previous, extra):
        bounds = [row.copy() for row in previous]
        for a, b, c in extra:
            if bounds[a][b] is None or c > bounds[a][b]:
                bounds[a][b] = c
        for p in E:
            for a in E:
                if bounds[a][p] is None:
                    continue
                for b in E:
                    if bounds[p][b] is None:
                        continue
                    v = bounds[a][p] + bounds[p][b]
                    if a == b and v > 0:
                        return None
                    if bounds[a][b] is None or v > bounds[a][b]:
                        bounds[a][b] = v
        return bounds

    def visit(ts, bounds):
        i = len(ts)
        if i < k:
            for t in cones:
                result = extend(bounds, edges[i, t])
                if result is not None:
                    yield from visit(ts + (t,), result)
            return
        # The strict inequalities needed for relative interiors can be
        # achieved simultaneously by averaging their individual witnesses.
        for j, t in enumerate(ts):
            for a, b, c in edges[j, t]:
                if (block[t][a] < block[t][b] and bounds[b][a] is not None
                        and bounds[b][a] == -c):
                    raise AssertionError(("forced boundary", ts, j, a, b))
        # Count equivalence classes of forced differences, modulo constants.
        dim = sum(not any(bounds[a][b] is not None and bounds[b][a] is not None
                          and bounds[a][b] + bounds[b][a] == 0 for b in range(a))
                  for a in E) - 1
        rho = tuple(sorted(set.intersection(*(set(t) for t in ts))))
        if dim != sum(map(len, ts)) - (k-1)*(n-1) or dim < len(rho):
            raise AssertionError(("dimension", ts, dim, rho))
        yield ts, rho, dim

    start = [[0 if a == b else None for b in E] for a in E]
    yield from visit((), start)


def check(n, k, permuted):
    flags, cones = braid_fan(n)
    chi = localization(n, flags, cones)
    weights = {}
    for s in cones:
        entries = [(t, chi((s, t))) for t in cones]
        weights[s] = [(t, v) for t, v in entries if v]
    rhs = Counter()
    cells = bounded = vertices = 0
    for ts, rho, dim in translated_cells(n, k, cones, permuted):
        cells += 1
        bounded += not rho
        vertices += dim == 0
        for terms in product(*(weights[t] for t in ts)):
            key = (rho,) + tuple(t for t, v in terms)
            rhs[key] += (-1)**(dim - len(rho)) * prod(v for t, v in terms)

    # Every explicitly accumulated term is checked, including cancellations.
    # A missing key can have nonzero LHS only when its total codimension
    # (the total number of rays counting multiplicity) is at most n-1.
    def low_codimension(key, remaining):
        if len(key) == k+1:
            yield key
        else:
            for t in cones:
                if len(t) <= remaining:
                    yield from low_codimension(key + (t,), remaining - len(t))

    keys = set(rhs).union(low_codimension((), n-1))
    for key in keys:
        left = chi(key)
        if left != rhs[key]:
            raise AssertionError((n, k, key, left, rhs[key]))
    print(f"n={n} k={k}: {cells} cells, {bounded} bounded, {vertices} vertices, "
          f"{len(keys)} explicit comparisons")
    return cells, bounded, vertices, len(keys)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--permuted", action="store_true",
                        help="permute translation exponents with seed 4242")
    options = parser.parse_args()
    cases = [(3, 3), (3, 4), (4, 2), (4, 3), (4, 4), (5, 2)]
    totals = [check(n, k, options.permuted) for n, k in cases]
    print("All checks passed. Totals (cells, bounded, vertices, comparisons):",
          tuple(map(sum, zip(*totals))))
