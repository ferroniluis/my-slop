"""Finite exact checks of Gupta v1.0.0, Lemmas 2.2, 2.3, A.1 and Remark 2.4.

Run with Python 3.10+ and no dependencies. All subsets are bit masks.
Ranks of integral matrices are computed over Q by fraction-free elimination.
"""
from functools import cache
from itertools import combinations
from math import gcd


def require(test, *context):
    if not test:
        raise AssertionError(context)


def independent(columns):
    """Yield original independent columns. Keys are row identifiers."""
    pivots = {}
    for original in columns:
        v = dict(original)
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                yield original
                break
            w = pivots[i]
            common = gcd(w[i], v[i])
            a, b = w[i] // common, v[i] // common
            v = {j: t for j in v.keys() | w.keys()
                 if (t := a * v.get(j, 0) - b * w.get(j, 0))}


def wedge(chain, n):
    """Exterior product of indicator vectors modulo the constant vector."""
    v = {0: 1}
    for flat in chain:
        out = {}
        last = (flat >> (n - 1)) & 1
        for mask, a in v.items():
            for i in range(n - 1):
                b = ((flat >> i) & 1) - last
                if b and not mask & (1 << i):
                    sign = (-1) ** (mask >> i).bit_count()
                    j = mask | (1 << i)
                    out[j] = out.get(j, 0) + a * b * sign
        v = {j: t for j, t in out.items() if t}
    return v


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x * y
    return c


def cases():
    def uniform(n, r, exclude=()):
        return [sum(1 << i for i in b) for b in combinations(range(n), r)
                if set(b) not in exclude]

    yield "rank one", 3, uniform(3, 1)
    yield "U(2,5)", 5, uniform(5, 2)
    yield "Boolean(4)", 4, uniform(4, 4)
    yield "U(2,3) + U(2,3)", 6, [x | y << 3 for x in uniform(3, 2)
                                  for y in uniform(3, 2)]
    lines = [{i - 1, j - 1, (i ^ j) - 1} for i, j in combinations(range(1, 8), 2)]
    fano = uniform(7, 3, lines)
    yield "Fano", 7, fano
    # Use the same seven columns over Q. Exactly one binary dependence
    # disappears, namely the triple of columns numbered 3, 5 and 6.
    def column(i):
        return tuple((i >> k) & 1 for k in range(3))

    def determinant(i, j, k):
        a, b, c = column(i)
        d, e, f = column(j)
        g, h, z = column(k)
        return a*(e*z-f*h) - b*(d*z-f*g) + c*(d*h-e*g)

    nonfano = [sum(1 << (i-1) for i in triple)
               for triple in combinations(range(1, 8), 3) if determinant(*triple)]
    require(set(nonfano) == set(fano) | {0b0110100}, "non-Fano relaxation")
    require(abs(determinant(3, 5, 6)) == 2, "relaxed determinant")
    yield "non-Fano", 7, nonfano
    yield "dual Fano", 7, [127 ^ b for b in fano]
    pairs = [{2*i, 2*i+1} for i in range(4)]
    forbidden = [a | b for a, b in list(combinations(pairs, 2))[:-1]]
    yield "Vamos", 8, uniform(8, 4, forbidden)


def check(name, n, bases):
    top = (1 << n) - 1
    r = [max((s & b).bit_count() for b in bases) for s in range(top+1)]
    h = r[top] - 1
    flats = [s for s in range(1, top) if all(
        s & (1 << i) or r[s | (1 << i)] > r[s] for i in range(n))]

    def flags(chain=(), start=0):
        yield chain
        for x in flats:
            if x != start and x & start == start:
                yield from flags(chain + (x,), x)

    cones = list(flags())
    incident = {c: [] for c in cones}
    for c in cones:
        if len(c) == h:
            for p in range(h+1):
                for sub in combinations(c, p):
                    incident[sub].append(c)
    wedges = {c: wedge(c, n) for c in cones}

    @cache
    def hilbert(x, y):
        # Chow Hilbert series on [x,y], grouped by first flat in the FY basis.
        coeff = [1] + [0] * max(0, r[y] - r[x] - 1)
        for z in flats + [top]:
            if z & x == x and z & y == z and r[z] - r[x] >= 2:
                for k, a in enumerate(hilbert(z, y)):
                    for j in range(1, r[z] - r[x]):
                        coeff[k+j] += a
        return coeff

    star, local, tangent = {}, {}, {}
    for c in cones:
        star[c] = [1]
        for x, y in zip((0,) + c, c + (top,)):
            star[c] = mul(star[c], hilbert(x, y))
        # Directly maximize a weight in relint(c), then use the subset definition
        # of the characteristic polynomial, independently of the flag minors.
        weight = {b: sum((x & b).bit_count() for x in c) for b in bases}
        best = max(weight.values())
        initial = [b for b in bases if weight[b] == best]
        poly = [0] * (h + 2)
        for s in range(top+1):
            poly[max((s & b).bit_count() for b in initial)] += (-1)**s.bit_count()
        require(sum(poly) == 0, name, c, "division by 1-s")
        local[c] = [sum(poly[:p+1]) for p in range(h+1)]
        for p in range(h+1):
            sub = {d for maximal in incident[c] for d in combinations(maximal, p)}
            tangent[c, p] = list(independent(wedges[d] for d in sorted(sub)))
            require(local[c][p] == (-1)**p * len(tangent[c, p]), name, c, p, "2.2")

    def boundary_columns(positive, p, q):
        for c in positive:
            if len(c) == q:
                for v in tangent[c, p]:
                    # Use ambient exterior coordinates separately in each
                    # target summand. Its embedding preserves the image rank.
                    yield {(c[:i] + c[i+1:], j): (-1)**i * a
                           for i in range(q) for j, a in v.items()}

    def evaluate(plus):
        positive = [c for c in cones if plus.issuperset(c)]
        b = [sum((-1)**(h-len(c)) * local[c][p] for c in positive)
             for p in range(h+1)]
        chow = [0] * (h+1)
        for c in cones:
            shift = sum(x not in plus for x in c)
            for k, a in enumerate(star[c]):
                chow[k+shift] += (-1)**(h-len(c)) * a
        require(b == chow and min(b) >= 0, name, plus, b, chow, "A.1 or 2.3")
        for p in range(h+1):
            ranks = [0] + [sum(1 for _ in independent(boundary_columns(positive, p, q)))
                           for q in range(1, h+1)] + [0]
            for q in range(h+1):
                size = sum(len(tangent[c, p]) for c in positive if len(c) == q)
                betti = size - ranks[q] - ranks[q+1]
                require(betti == (b[p] if p+q == h else 0), name, plus, p, q, "2.4")
        return b

    results = {}
    for seed in range(n):
        for signs in (0, 1, 5, 11, 42):
            w = [(-1)**((signs >> i) & 1) * (1 << i) for i in range(n-1)]
            w.append(-sum(w))
            w = w[seed:] + w[:seed]
            values = {x: sum(w[i] for i in range(n) if x & (1 << i)) for x in flats}
            require(sum(w) == 0 and all(values.values()), name, w)
            plus = frozenset(x for x in flats if values[x] > 0)
            for side in (plus, frozenset(flats) - plus):
                if side not in results:
                    results[side] = evaluate(side)
            require(results[plus] == results[frozenset(flats)-plus][::-1], name, w)
    print(f"{name:18} {len(cones):4} cones, {len(results):3} sign patterns")
    return len(cones), len(results)


if __name__ == "__main__":
    totals = list(zip(*(check(*case) for case in cases())))
    print("Passed for", sum(totals[0]), "cones and", sum(totals[1]), "sign patterns.")
