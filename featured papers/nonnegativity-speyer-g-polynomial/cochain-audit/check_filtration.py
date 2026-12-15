"""Direct exact cellular test of D_k, including the relative homology.

Run using Python 3.10+ without -O. No third-party libraries are used.
The adjacent audit supplies the labelled matroids and the external numerical
benchmark. The construction of D and its boundary matrices below uses only
the rank function and w. It never uses the dimension or purity of T_k.
"""
import argparse
from collections import defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'gupta-audit'))
from check_gupta_minors import connected, matroids, paving_g, uniform_g


def clipped_fan(M, radius):
    """Truncate the fine fan by max(x)-min(x) <= radius in min(x)=0 coordinates."""
    top = len(M)-1
    n = top.bit_count()
    flats = [s for s in range(1, top) if all(
        s & (1 << i) or M[s | (1 << i)] > M[s] for i in range(n))]
    points = [(0,)*n] + [tuple(radius*((s >> i) & 1) for i in range(n))
                        for s in flats]
    layers = [set() for _ in range(M[top])]

    def visit(chain, lower):
        if chain:
            layers[len(chain)-1].add(frozenset(chain))
        layers[len(chain)].add(frozenset((0,) + chain))
        for j, upper in enumerate(flats, 1):
            if upper != lower and upper & lower == lower:
                visit(chain+(j,), upper)
    visit((), 0)
    return points, layers


def subdivide(points, layers, w):
    """Insert u_i=u_j one wall at a time, retaining every face, including cap faces."""
    if len(layers) == 1:
        return
    for i, j in combinations(range(len(w)), 2):
        height = [x[i] + w[i] - x[j] - w[j] for x in points]
        plus = {a for a, z in enumerate(height) if z > 0}
        minus = {a for a, z in enumerate(height) if z < 0}
        if not plus or not minus:
            continue
        crossings = {}
        for edge in layers[1]:
            a, b = edge
            A, B = height[a], height[b]
            if A*B < 0:
                v = tuple(A*y - B*x for x, y in zip(points[a], points[b]))
                # All vertex equations are differences with integral RHS.
                assert all(z % (A-B) == 0 for z in v)
                crossings[edge] = len(points)
                points.append(tuple(z // (A-B) for z in v))
        if not crossings:
            continue
        new = [set() for _ in layers]
        for d, layer in enumerate(layers):
            for face in layer:
                pos, neg = face & plus, face & minus
                if not pos or not neg:
                    new[d].add(face)
                    continue
                section = (face - pos - neg) | frozenset(
                    crossings[e] for a in pos for b in neg
                    if (e := frozenset((a, b))) in crossings)
                assert section and d > 0
                new[d-1].add(section)
                new[d].update((pos | section, neg | section))
        layers[:] = new
    assert len(set(points)) == len(points)


def boundary_matrices(layers):
    """Choose orientations by propagating signs around each polytope's ridges."""
    cells = [sorted(layer, key=lambda x: tuple(sorted(x))) for layer in layers]
    boundaries = [[{} for _ in cells[0]]]
    for d in range(1, len(cells)):
        faces_at = defaultdict(list)
        for i, face in enumerate(cells[d-1]):
            for v in face:
                faces_at[v].append(i)
        columns = []
        for face in cells[d]:
            facets = {i for v in face for i in faces_at[v] if cells[d-1][i] <= face}
            if d == 1:
                a, b = sorted(facets)
                columns.append({a: -1, b: 1})
                continue
            at_ridge = defaultdict(list)
            for i in facets:
                for ridge in boundaries[-1][i]:
                    at_ridge[ridge].append(i)
            root = min(facets)
            signs, stack = {root: 1}, [root]
            while stack:
                i = stack.pop()
                for ridge, s in boundaries[-1][i].items():
                    a, b = at_ridge[ridge]
                    j = b if i == a else a
                    required = -signs[i] * s * boundaries[-1][j][ridge]
                    if j not in signs:
                        signs[j] = required
                        stack.append(j)
                    assert signs[j] == required
            assert signs.keys() == facets
            columns.append(signs)
        boundaries.append(columns)
    return cells, boundaries


def exact_rank(columns):
    pivots = {}
    for c in columns:
        while c:
            j = min(c)
            if j not in pivots:
                pivots[j] = c
                break
            v = pivots[j]
            g = gcd(c[j], v[j])
            a, b = v[j]//g, c[j]//g
            c = {i: z for i in c.keys() | v.keys()
                 if (z := a*c.get(i, 0) - b*v.get(i, 0))}
    return len(pivots)


def homology(boundaries, grades, upper, lower=-1):
    """Betti numbers of (D_upper,D_lower), ordinary for lower=-1."""
    ranks = [0]
    sizes = []
    for d, layer in enumerate(grades):
        ids = [i for i, g in enumerate(layer) if lower < g <= upper]
        sizes.append(len(ids))
        if d:
            ranks.append(exact_rank({j: s for j, s in boundaries[d][i].items()
                                     if lower < grades[d-1][j] <= upper} for i in ids))
    ranks.append(0)
    return [size-ranks[d]-ranks[d+1] for d, size in enumerate(sizes)]


def check(M, w, g):
    n, r = len(w), M[-1]
    # Subset sums being distinct suffices for both transversality conditions.
    sums = [0]
    for a in w:
        sums += [a + b for b in sums]
    assert len(set(sums)) == 1 << n
    R = n*(max(w)-min(w))+1
    points, layers = clipped_fan(M, R)
    subdivide(points, layers, w)
    cells, boundaries = boundary_matrices(layers)
    bases = [tuple(i for i in range(n) if (s>>i)&1)
             for s in range(1 << n) if s.bit_count() == r and M[s] == r]

    def grade(face):
        # The average is in the relative interior. Clear its denominator.
        u = [len(face)*a + sum(points[v][i] for v in face) for i, a in enumerate(w)]
        weights = [sum(u[i] for i in b) for b in bases]
        best = max(weights)
        return len(set.intersection(*(set(b) for b, a in zip(bases, weights) if a == best)))

    grades = [[grade(face) for face in layer] for layer in cells]
    assert 0 not in grades[0]
    for d in range(1, r):
        for i, column in enumerate(boundaries[d]):
            assert all(grades[d-1][j] <= grades[d][i] for j in column)
    assert sum(row.count(1) for row in grades[1:]) == 0
    q = [1]
    for k in range(1, r+1):
        q.append(g[k]-q[-1])
        absolute = homology(boundaries, grades, k)
        relative = homology(boundaries, grades, k, k-1)
        assert absolute == [int(d == 0) + (q[k] if d == k-1 else 0)
                            for d in range(r)], (M, w, k, absolute, q)
        assert relative == [g[k] if d == k-1 else 0 for d in range(r)], (M, w, k, relative, g)
    assert q[-1] == 0
    return sum(map(len, cells))


def examples():
    # For rank-three configurations list the lines of size at least three.
    fano = {1 << (i-1) | 1 << (j-1) | 1 << ((i ^ j)-1)
            for i in range(1, 8) for j in range(1, i)}
    pappus = {sum(1 << i for i in t) for t in
              [(0,1,2), (3,4,5), (0,4,6), (1,3,6), (0,5,7), (2,3,7), (1,5,8), (2,4,8)]}
    for name, n, r, forbidden in [
            ('Fano', 7, 3, fano), ('non-Fano', 7, 3, fano - {52}),
            ('dual Fano', 7, 4, {127 ^ s for s in fano}),
            ('non-Pappus', 9, 3, pappus),
            ('Vamos', 8, 4, {15, 51, 195, 60, 204}), ('uniform', 8, 4, set())]:
        assert all(x.bit_count() == r for x in forbidden)
        assert all((x & y).bit_count() <= r-2 for x, y in combinations(forbidden, 2))
        M = tuple(r-1 if s in forbidden else min(r, s.bit_count()) for s in range(1<<n))
        assert connected(M)
        g = uniform_g(r, n)
        g[1] -= len(forbidden)
        g[2] -= len(forbidden)
        yield name, n, M, g


def shifts(n):
    w = tuple(1 << i for i in range(n))
    yield w
    yield w[::-1]
    rng = Random(260121+n)
    while True:
        t = tuple(rng.sample(range(1, 10**6), n))
        sums = [0]
        for a in t:
            sums += [x + a for x in sums]
        if len(set(sums)) == (1 << n):
            yield t
            return


def run(small):
    total = checks = pairs = 0
    if small:
        for n in range(2, 7):
            count = 0
            for M in matroids(n):
                if connected(M):
                    count += 1
                    total += check(M, next(shifts(n)), paving_g(M))
                    checks += 1
                    pairs += M[-1]
            print(n, count, 'connected labelled matroids', flush=True)
        assert checks == 1231
    for name, n, M, g in examples():
        counts = [check(M, w, g) for w in shifts(n)]
        print(name, g, counts, flush=True)
        total += sum(counts)
        checks += len(counts)
        pairs += len(counts)*M[-1]
    print('Passed:', checks, 'filtrations,', pairs, 'levels,', total, 'cells')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O. Assertions are essential.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--examples-only', action='store_true')
    run(not parser.parse_args().examples_only)
