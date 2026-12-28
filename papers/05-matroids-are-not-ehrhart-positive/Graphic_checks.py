"""Small exact checks for quadratic and cubic Ehrhart coefficients of graphic matroids.

Run with Python 3.10 or later. Only the standard library is needed.
Subsets are encoded by bit masks. These tests illustrate identities in
the proof. They do not enumerate the large counterexample.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache, reduce
from itertools import combinations, permutations, product
from math import factorial, prod
from operator import or_
from random import Random


def require(actual, expected, *context):
    if actual != expected:
        raise AssertionError((actual, expected, *context))


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s - 1) & mask
    yield 0


def partitions(mask):
    """Unordered partitions into nonempty blocks."""
    if not mask:
        yield ()
        return
    v = mask & -mask
    for extra in subsets(mask ^ v):
        block = v | extra
        for others in partitions(mask ^ block):
            yield (block,) + others


def components(vertices, edges):
    """Component masks of the induced graph, including isolated vertices."""
    blocks = [1 << i for i in range(vertices.bit_length()) if vertices >> i & 1]
    for e in edges:
        if e & vertices != e:
            continue
        hits = [b for b in blocks if b & e]
        if len(hits) == 2:
            blocks.remove(hits[0])
            blocks.remove(hits[1])
            blocks.append(hits[0] | hits[1])
    return tuple(blocks)


def rank(vertices, edges):
    return vertices.bit_count() - len(components(vertices, edges))


def hall(sets):
    """Strict Hall inequalities on every nonempty subfamily."""
    d = len(sets)
    tests = []
    for k in range(2, d + 1):
        for I in combinations(range(d), k):
            size = reduce(or_, (sets[i] for i in I)).bit_count()
            tests.append((I, size))
    for a in product(*(range(1, s.bit_count()) for s in sets)):
        if all(sum(a[i] for i in I) < size for I, size in tests):
            yield a


def brion(sets, x):
    """Evaluate the rational expression indexed by ordered subfamilies."""
    d = len(sets)
    total = Q(0)
    for k in range(d + 1):
        for I in permutations(range(d), k):
            chain = [Q(0)] + [x[i] for i in I] + [Q(1)]
            den = prod(b - a for a, b in zip(chain, chain[1:]))
            den *= prod(1 - x[i] for i in range(d) if i not in I)
            used, term = 0, Q((-1) ** k)
            for i in I:
                term *= x[i] ** (sets[i] & ~used).bit_count()
                used |= sets[i]
            total += term / den
    return total


def check_brion():
    count = 0
    for d in (1, 2, 3):
        x = (Q(1, 7), Q(5, 6), Q(3, 8))[:d]
        for sets in product(range(1, 16), repeat=d):
            direct = sum(prod(t ** (i - 1) for t, i in zip(x, a)) for a in hall(sets))
            require(brion(sets, x), direct, "Brion", sets)
            count += 1
    print("Brion and strict Hall sums agree for", count, "ordered families.")


def check_graph(name, n, pairs):
    """Compare direct counts, simplex coordinates, and nested deletions."""
    edges = [(1 << a) | (1 << b) for a, b in pairs]
    m = len(edges)
    V, E = (1 << n) - 1, (1 << m) - 1

    @cache
    def r(S):
        return rank(V, [e for i, e in enumerate(edges) if S >> i & 1])

    R = r(E)
    weights = Counter()
    for blocks in partitions(V):
        k = len(blocks)
        if k >= 2:
            cross = sum(1 << i for i, e in enumerate(edges)
                        if all(b & e != e for b in blocks))
            weights[cross] += (-1) ** k * factorial(k - 2)
    weights = {a: w for a, w in weights.items() if w}
    for S in subsets(E):
        require(sum(w for a, w in weights.items() if a & S), r(S), "rank", S)

    # Count dilated bases in a box by the rank inequalities. The degree
    # is at most m - 1. Interpolate using forward differences.
    tests = [(tuple(i for i in range(m) if S >> i & 1), r(S))
             for S in subsets(E) if r(S) < min(S.bit_count(), R)]
    values = []
    for t in range(m):
        values.append(sum(1 for u in product(range(t + 1), repeat=m)
                          if sum(u) == t * R
                          and all(sum(u[i] for i in I) <= t * b for I, b in tests)))
    quadratic, cubic, basis = Q(0), Q(0), [Q(1)]
    for k in range(m):
        if k >= 2:
            quadratic += values[0] * basis[2]
        if k >= 3:
            cubic += values[0] * basis[3]
        values = [b - a for a, b in zip(values, values[1:])]
        basis = [(a - k * b) / (k + 1)
                 for a, b in zip([Q(0)] + basis, basis + [Q(0)])]

    degree_two = sum(Q(prod(weights[s] for s in sets), 2 * prod(a))
                     for sets in product(weights, repeat=2) for a in hall(sets))
    require(degree_two, quadratic, "quadratic coefficient", name)
    integrated = sum(Q(prod(weights[s] for s in sets), 6 * prod(a))
                     for sets in product(weights, repeat=3) for a in hall(sets))
    require(integrated, cubic, "cubic coefficient", name)

    # Check the expected variation inequality on every interval A <= A | D
    # for one fixed spanning tree. The recursion averages over all orders of D.
    tree = next(S for S in subsets(E) if r(S) == S.bit_count() == R)

    @cache
    def h(A):
        return (tree & A).bit_count() - R + r(E ^ A)

    @cache
    def variation(A, D):
        if not D:
            return Q(0)
        return sum(abs(h(A | i) - h(A)) + variation(A | i, D ^ i)
                   for i in [1 << j for j in range(m)] if D & i) / D.bit_count()

    @cache
    def coeff(A, S):
        return sum((-1)**(S ^ C).bit_count() * h(A | C) for C in subsets(S))

    for A in subsets(E):
        for D in subsets(E ^ A):
            H = sum(coeff(A,S) * (h(A | S)-h(A)) for S in subsets(D))
            require(variation(A,D) >= H, True, "variation", name, A, D)
    print(name, "passes the quadratic variation bound on", 3**m, "intervals.")

    # Independent evaluation using the three-color identity in the paper.
    graphs = {S: [e for i, e in enumerate(edges) if S >> i & 1] for S in subsets(E)}

    @cache
    def laws(z):
        return {S: (1-z)**S.bit_count() * z**(m-S.bit_count()) for S in subsets(E)}

    @cache
    def parts(W,S):
        return components(W,graphs[S])

    @cache
    def expected_count(z,W):
        return sum(p * len(parts(W,S)) for S,p in laws(z).items())

    @cache
    def same_color(u,v,W):
        return sum(p * sum(expected_count(v,W^D) for D in parts(W,S))
                   for S,p in laws(u).items())

    def color_formula(t,u,v):
        total = Q(0)
        for A,prob in laws(t).items():
            blocks = parts(V,A)
            k = len(blocks)
            full = (1 << k) - 1
            lifted = [sum(b for i,b in enumerate(blocks) if S >> i & 1)
                      for S in range(full + 1)]
            a = k - 1 + sum(same_color(u,v,V^D) - expected_count(u,V^D) for D in blocks)
            b = sum((-1)**(full^S^T).bit_count() * expected_count(u,lifted[S])
                    * expected_count(v,lifted[T])
                    for S in subsets(full) for T in subsets(full^S))
            total += prob * (a + b)
        return total

    @cache
    def correction(A, B):
        # The vertices after contracting A are the components of A.
        # Sum rank losses at these vertices and subtract the minor rank.
        blocks = components(V, [e for i, e in enumerate(edges) if A >> i & 1])
        loss = 0
        for block in blocks:
            touched = sum(1 << i for i, e in enumerate(edges) if e & block)
            loss += r(B) - r(A | (B & ~touched))
        return loss - (r(B) - r(A))

    for t, u, v in permutations((Q(1, 7), Q(5, 6), Q(3, 8))):
        p, q = sorted((u, v))
        direct = sum(weights[a] * weights[b] * weights[c] * t ** a.bit_count()
                     * u ** (b & ~a).bit_count() * v ** (c & ~(a | b)).bit_count()
                     for a, b, c in product(weights, repeat=3))
        require(color_formula(t,u,v), direct, "color formula", name,t,u,v)
        nested = Q(0)
        for a, w in weights.items():
            for B in subsets(E ^ a):
                for A in subsets(B):
                    prob = p ** (E ^ a ^ B).bit_count()
                    prob *= (q - p) ** (B ^ A).bit_count() * (1 - q) ** A.bit_count()
                    value = (R - r(B)) * (R - r(A))
                    if u > v:
                        value += correction(A, B)
                    nested += w * t ** a.bit_count() * prob * value
        require(nested, direct, "nested deletions", name, t, u, v)
    print(name, "passes all six parameter orders. Cubic coefficient =", cubic)


def check_cycle(n, rng, samples):
    """Check the proper arcs and the two complementary cycles."""
    V = (1 << (2 * n)) - 1
    edges = [(1 << (2 * i + a)) | (1 << (2 * ((i + 1) % n) + b))
             for i in range(n) for a in (0, 1) for b in (0, 1)]
    layers = [3 << (2 * i) for i in range(n)]
    arcs = [[sum(layers[(i + j) % n] for j in range(length))
             for length in range(n + 1)] for i in range(n)]

    for trial in range(samples):
        if trial == 0:
            first, red, blue = [], edges, edges
        else:
            first = [e for e in edges if rng.randrange(8) == 0]
            red = [e for e in edges if rng.randrange(8) < 7]
            blue = [e for e in edges if rng.randrange(8) < 7]
        blocks = components(V, first)
        K = (1 << len(blocks)) - 1
        lifted = [sum(b for i, b in enumerate(blocks) if S >> i & 1)
                  for S in range(K + 1)]

        def arc_parts(graph):
            @cache
            def size(U):
                return len(components(U, graph))

            global_part = []
            for W in lifted:
                # The sum of the proper-arc differences telescopes.
                local = sum(size(W & row[n - 1]) - size(W & row[n - 2]) for row in arcs)
                total = W.bit_count()
                for i, row in enumerate(arcs):
                    for length in range(2, n):
                        U = W & row[length]
                        a, b = layers[i], layers[(i + length - 1) % n]
                        delta = size(U) - size(U & ~a) - size(U & ~b) + size(U & ~(a | b))
                        interior = row[length] & ~(a | b)
                        if interior & ~W:
                            require(delta, 0, "missing interior site", n, trial)
                        total += delta
                require(local, total, "telescoping", n, trial)
                remainder = size(W) - local
                sizes = [(W & layer).bit_count() for layer in layers]
                if min(sizes) == 0:
                    require(remainder, 0, "empty layer", n, trial)
                elif max(sizes) == 1:
                    cycle = sum((e & W) == e for e in graph) == n
                    require(remainder, int(cycle), "single site per layer", n, trial)
                global_part.append(remainder)
            return global_part, [size(U) for U in lifted]

        a, f = arc_parts(red)
        b, g = arc_parts(blue)

        def pairing(h, k):
            return sum((-1) ** (K ^ S ^ T).bit_count() * h[S] * k[T]
                       for S in subsets(K) if h[S] for T in subsets(K ^ S) if k[T])

        count = 0
        for bits in range(1 << n):
            W = sum(1 << (2 * i + ((bits >> i) & 1)) for i in range(n))
            if any(bool(e & W) and bool(e & ~W) for e in first):
                continue
            if (sum(e & W == e for e in red) == n
                    and sum(e & W == 0 for e in blue) == n):
                count += 1
        require(pairing(a, b), count, "winding cycles", n, trial)
        if trial == 0:
            require(count, 2 ** n, "all cycles", n)

        # Group a product over partitions according to equal or distinct blocks.
        if len(blocks) <= 6:
            raw = sum((-1) ** len(P) * factorial(len(P) - 2)
                      * sum(f[S] for S in P) * sum(g[S] for S in P)
                      for P in partitions(K) if len(P) >= 2)
            diagonal = sum(f[K ^ (1 << i)] * g[K ^ (1 << i)] for i in range(len(blocks)))
            require(diagonal + pairing(f, g), raw, "partition pairing", n, trial)
    print(n, "layers pass", samples, "tests of proper arcs and complementary cycles.")


if __name__ == "__main__":
    # Exact upper bound from the two integral inequalities, using log 100 < 5.
    n = 100
    lower = Q(3 * 2**n,n**2*(2*n-2)*(2*n-1))
    upper = 128 * 10**4 * n**4 * 80**3
    require(upper-lower < -6 * 10**21, True, "finite bound")
    print("G_100 cubic upper bound =", (upper-lower)/6)
    check_brion()
    check_graph("4-cycle", 4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    check_graph("K4", 4, list(combinations(range(4), 2)))
    check_graph("4-cycle with a doubled edge", 4,
                [(0, 1), (1, 2), (2, 3), (3, 0), (0, 1)])
    random_source = Random(20261228)
    for layers_count in (3, 4, 5):
        check_cycle(layers_count, random_source, 12)
