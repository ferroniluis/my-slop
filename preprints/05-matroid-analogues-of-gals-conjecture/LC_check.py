"""Exact verifier and graph constructor for Sharp log-concavity constants for face vectors.

Requires only Python 3.9 or later. Run without arguments for all checks.
Use --part {shadows,higher,large,finite,examples} to run a single part.
The default is to check all tables, including the exact boundary cases.
With --enumerate, also count cliques using the generated adjacency graph
for every successful direct check in the finite part.
Here "ordinary" in the flag proof means Q >= 48/11, and "normalized"
means R >= 2. The check of the shadows uses "colored" to distinguish FFK
from Kruskal-Katona.
Pass a vector to construct a graph, e.g. python3 LC_check.py 1 16 48 32 4

Graph data consist of groups (weight, earlier neighborhood lengths) in color
order. A vertex is adjacent to precisely the indicated initial segments in
the earlier colors. The --edges option also prints the graph explicitly.
"""
from argparse import ArgumentParser
from math import comb, factorial, isqrt, prod
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from itertools import chain


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


# Kruskal-Katona and Frankl-Furedi-Kalai growth. Zero colors means uncolored.
@lru_cache(maxsize=50000)
def complete(d, k, n):
    """The value d=0 denotes the uncolored case."""
    if d == 0:
        return comb(n, k)
    s, p = divmod(n, d)
    return sum(comb(p,i)*comb(d-p,k-i)*(s+1)**i*s**(k-i)
               for i in range(max(0,k-d+p), min(k,p)+1))


def growth(d, k, m):
    if not m:
        return 0
    if k == 1:
        return complete(d, 2, m)
    l, h = (k, 2 * k)
    while complete(d, k, h) <= m:
        l, h = (h, 2 * h)
    while l + 1 < h:
        j = (l + h) // 2
        if complete(d, k, j) <= m:
            l = j
        else:
            h = j
    return complete(d, k + 1, l) + growth(max(0, d - 1), k - 1, m - complete(d, k, l))


def previous(d, k, m, w, c):
    """Possible initial entries when positions k,k+1 are m,w."""
    if k == 1:
        if m * m * (d - 1) >= 2 * c * d * w:
            yield (1, m, w)
        return
    top = m * m * k * (d - k) * c.denominator // (w * (k + 1) * (d - k + 1) * c.numerator)
    e = k * (k - 1) // 2
    for p in range(top, 0, -1):
        if (p**k * comb(d,k)**(k-1) * c.denominator**e
                < c.numerator**e * m**(k-1) * comb(d,k-1)**k):
            break
        for a in previous(d, k - 1, p, m, c):
            yield (a + (w,))


def finish(d, a, w, c):
    """Only a lower bound w is fixed on the next coefficient."""
    k = len(a) - 1
    if k == d:
        yield a
        return
    high = a[k] ** 2 * k * (d - k) * c.denominator // (a[k - 1] * (k + 1) * (d - k + 1) * c.numerator)
    for v in range(w, high + 1):
        yield from finish(d, a + (v,), 1, c)


def shadow_checks(colored):
    c = F(3249, 3100) if colored else F(2420, 2331)
    p, q = (c.numerator, c.denominator)
    counts = Counter()
    sing = Counter()
    pre = []
    bad = []
    k = 1 if colored else 2
    while p ** (k + 1) * 16 < q ** (k + 1) * 81:
        s = 1
        while p ** (k + 1) * (2 * s) ** 4 < q ** (k + 1) * (2 * s + 1) ** 4:
            s += 1
        d = k + 1
        while p ** (d - k) < q ** (d - k) * s * s:
            counts['rank pairs'] += 1
            A, B = (comb(d, k), comb(d, k + 1))
            j = k * (d - k)
            p1, q1 = (p ** j * A * A, q ** j)
            j = k * (k + 1) // 2
            p2, q2 = (p ** j * A ** (k + 1), q ** j * B ** k)
            intervals = [(A, A * s ** k - 1)]
            while intervals:
                l, h = intervals.pop()
                if h * h * q1 < p1:
                    counts['below minimum'] += 1
                    continue
                w = growth(d if colored else 0, k, l) + 1
                if w ** k * p2 > h ** (k + 1) * q2:
                    counts['below first violation'] += 1
                    continue
                if l < h:
                    j = (l + h) // 2
                    intervals.extend([(l, j), (j + 1, h)])
                    counts['bisections'] += 1
                    continue
                sing[k] += 1
                for a in previous(d, k, l, w, c):
                    pre.append((d, k, a))
                    bad.extend(finish(d, a[:-1], w, c))
            d += 1
        k += 1
    print('Colored' if colored else 'Ordinary', c, dict(counts), flush=True)
    print('Singletons by rank', dict(sing), 'prefixes', pre, 'exceptions', bad, flush=True)
    expected = (1696,87044,[111,108,21,1]) if colored else (2529,94581,[3,9,12,10,3,2])
    nr, nb, row = expected
    check(counts['rank pairs'] == nr and counts['bisections'] == nb, 'shadow ranges')
    check(dict(sing) == dict(enumerate(row,2)), 'shadow table')
    if colored:
        check(pre == [(6, 3, (1, 8, 25, 38, 31))], 'colored prefixes')
        check(bad == [(1, 8, 25, 38, 31, u, 1) for u in range(9, 13)], 'colored exceptions')
    else:
        check(pre == [(7, 3, (1, 8, 26, 44, 43)), (8, 6, (1, 10, 40, 86, 111, 88, 42, 11))], 'prefixes')
        check(bad == [(1, 10, 40, 86, 111, 88, 42, 11, 1)], 'simplicial exception')
    for a in bad:
        d = len(a) - 1
        ratios = [F(a[i]**2*i*(d-i), a[i-1]*a[i+1]*(i+1)*(d-i+1))
                  for i in range(1,d)]
        check(min(ratios) == c, 'sharpness')
        check(any((growth(d if colored else 0, i, a[i]) < a[i + 1] for i in range(1, d))), 'violation')


# Integer roots and the exact graph construction.
def balanced_checks():
    """Balanced case, degree three. Test the full range left by the proof."""
    bad = []
    for e in range(1, 3*90**2):
        v = isqrt(3*e + 2)
        r = e - v*v//3
        K = (v//3)*((v+1)//3)*((v+2)//3) + r*r//4
        n0 = 1 + isqrt((135*e - 1)//44)
        t0 = 44*e*e//(135*n0)
        if t0 > K:
            n1 = 44*e*e//(135*(K+1))
            bad.append((e, n0, n1, K+1, t0))
    check(bad == [(45, 12, 12, 55, 55)], ("balanced cubic cases", bad))
    print("Balanced exception in degrees at least three:", (1, 12, 45, 55))


def floor_root(a, n):
    lo, hi = (0, 1 << (a.bit_length() + n - 1) // n)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m ** n <= a:
            lo = m
        else:
            hi = m
    return lo


def symmetric(v):
    row = [1]
    for x in v:
        row.append(0)
        for j in range(len(row) - 1, 0, -1):
            row[j] += x * row[j - 1]
    return row


def boxes(h, n):
    """Equitable product and mixed radix correction for h > 0."""
    s = floor_root(h, n)
    t = [s] * (n - 1)
    for j in range(n - 1):
        if (s + 1) ** (j + 1) * s ** (n - j - 1) > h:
            break
        t[j] += 1
    yield (s, tuple(t))
    rem = h - s * prod(t)
    for j, v in enumerate(t):
        rem, digit = divmod(rem, v)
        if digit:
            yield (1, tuple(t[:j] + [digit] + [1] * (n - 2 - j)))
    check(rem == 0, 'digit overflow')


@lru_cache(maxsize=50000)
def full(i, h):
    """Product P and clique numbers V_j outside the first color."""
    v = [0] * (i + 1)
    if not h:
        return (0, v)
    groups = list(boxes(h, i - 1))
    for w, t in groups:
        for j, x in enumerate(symmetric(t), 1):
            v[j] += w * x
    check(v[i - 1] == h, 'wrong product sum')
    return (prod(groups[0][1]), v)


@lru_cache(maxsize=100000)
def layer(i, m, A):
    h, r = divmod(m, A)
    P, v = full(i, h)
    f = [0] + [v[k] + A * v[k - 1] for k in range(1, i + 1)]
    if r:
        for k in range(1, i + 1):
            f[k] += comb(i - 2, k - 1) + (r * comb(i - 2, k - 2) if k >= 2 else 0)
    check(f[i] == m, 'wrong top count')
    return (A * P if h else r, f)


def fits(a, A, output=False):
    rem = list(a)
    d = len(a) - 1
    groups = [[] for _ in a] if output else None
    need = 1
    for i in range(d, 2, -1):
        if rem[i] < need:
            return False
        need, f = layer(i, rem[i], A)
        if output:
            h, r = divmod(rem[i], A)
            if h:
                groups[i] = [(w, (A,) + v) for w, v in boxes(h, i - 1)]
            if r:
                groups[i].append((1, (r,) + (1,) * (i - 2)))
        for k in range(1, i):
            rem[k] -= f[k]
    if not need <= rem[2] <= A * (rem[1] - A):
        return False
    if not output:
        return True
    b, r = divmod(rem[2], A)
    groups[1] = [(A, ())]
    if b:
        groups[2].append((b, (A,)))
    if r:
        groups[2].append((1, (r,)))
    if rem[1] > A + b + bool(r):
        groups[2].append((rem[1] - A - b - bool(r), (0,)))
    return groups


def confirm(a, groups):
    counts = [1] + [0] * (len(a) - 1)
    for i, row in enumerate(groups[1:], 1):
        for w, t in row:
            check(len(t) == i - 1 and w > 0, 'bad group')
            for j, x in enumerate(t, 1):
                if x:
                    size, base = groups[j][0]
                    check(x <= size and all((u <= v for u, v in zip(t, base))), 'incomplete neighborhood')
            for k, u in enumerate(symmetric(t), 1):
                counts[k] += w * u
    check(counts == list(a), 'incorrect face vector')


def edges(groups):
    first = []
    pos = 1
    for row in groups[1:]:
        first.append(pos)
        for w, v in row:
            for start, n in zip(first, v):
                for a in range(start, start + n):
                    for b in range(pos, pos + w):
                        yield (a, b)
            pos += w


def count_edges(a, pairs):
    """Count cliques in the edge list without the multipartite assumption."""
    later = [set() for _ in range(a[1] + 1)]
    for v, w in pairs:
        check(1 <= v < w <= a[1] and w not in later[v], 'invalid edge')
        later[v].add(w)
    totals = [1] + [0] * (len(a) - 1)

    def visit(C, k):
        for v in C:
            totals[k] += 1
            visit(C & later[v], k + 1)
    visit(set(range(1, len(later))), 1)
    check(totals == list(a), 'direct enumeration')

# All radical bounds are rounded outwards on a grid of mesh 1/D.
D = 10 ** 23


@lru_cache(None)
def down(x, n):
    x = F(x)
    return F(floor_root(x.numerator * D ** n // x.denominator, n), D)


def up(x, n):
    return down(x, n) + F(1, D)


def ceilq(x):
    return -(-x.numerator // x.denominator)


# Squared scale coefficient. Degree zero denotes the limiting coefficient here.
@lru_cache(None)
def G2(d, i):
    if d == 0:
        return F(4, factorial(i) ** 2 * 2 ** ((i - 1) * (i - 2)))
    return F(comb(d, i) ** 2, comb(d, 2) ** i * 2 ** (i * (i - 2)))


def dy2(d):
    return comb(d, 2) * 2 ** (d - 2)


# Uniform bounds for an interval of smallest entries starting at s.
@lru_cache(None)
def big_coeff(i, k, s):
    n = i - 1
    R, W = (comb(n - 1, k - 2), comb(n - 1, k - 1))
    g = 1 + F(1, 8 * s * s)
    base = (R + (i == k + 1)) * g ** (k - 1) + F(R, s ** (k - 1))
    extra = (n - 1) * R * (g + F(1, n * s)) ** (k - 2) / s
    if i <= 13:
        digits = sum((symmetric([s + 1] * h + [1] * (n - 1 - h))[k - 2] for h in range(1, n)))
        extra = min(extra, F(digits, s ** (k - 1)))
    return (base + extra, W * F(s, s + 1) ** (n - k))


@lru_cache(None)
def crude(i, k):
    R = comb(i - 2, k - 2) + (i == k + 1)
    return min((max(R * m ** (i - k), big_coeff(i, k, m)[0]) for m in range(1, 14)))


# Triples (upper coefficient, lower coefficient, upper limit on x). None means infinity.
@lru_cache(None)
def groups(i, k):
    n = i - 1
    R, W = (comb(n - 1, k - 2), comb(n - 1, k - 1))
    delta = i == k + 1
    if i >= 16:
        return [(crude(i, k), F(0), None)]
    ans = [(F(R + delta), F(W), 1)]
    M = {4: 20, 5: 9, 6: 6, 7: 4, 8: 3, 9: 3, 10: 3, 11: 2}.get(i, 1)
    for s in range(1, M):
        aa, bb = (0, None)
        for h in range(s ** n, (s + 1) ** n):
            P, v = full(i, h)
            for theta in (0, 1):
                aj = F((v[k - 1] + delta * P + R * theta) ** n, (h + theta) ** (k - 1))
                aa = max(aa, aj)
            bj = F(v[k] ** n, h ** k)
            if bb is None or bj < bb:
                bb = bj
        ans.append((up(aa, n), down(bb, n), s + 1))
    starts = list(range(M, 41)) + [55, 75, 100, 150, 225, 340, 510, 765, 1150, 2000, 5000, 100000]
    for s, last in zip(starts, starts[1:] + [None]):
        a, b = big_coeff(i, k, s)
        if last:
            a = min(a, (R + delta) * last ** (i - k))
        ans.append((a, b, last))
    return ans


# Maximum of (a-bv) v^(k-1) min(1,u/v) over 0<=v<=r. None omits the last factor.
def curve(a, b, k, r, u):
    t = (k - 1) * a / (k * b) if b else r
    v = min(r, t)
    if u and u < v:
        v = max(u, min(r, (k - 2) * a / ((k - 1) * b) if b else r))
        return (a - b * v) * v ** (k - 2) * u
    return (a - b * v) * v ** (k - 1)


def tail(k):
    i = max(k + 1, 55)
    z = up(F(1, 2 ** (k - 1)), 2)
    ratio = z * (i + 1) / (i + 1 - k)
    check(ratio < 1, 'tail ratio')
    return 4 * i * comb(i - 2, k - 2) * F(9, 8) ** (k - 1) * z ** (i - k) / (1 - ratio)


def estimate(k, d, l, h, sig, ordinary=False):
    d0 = d if d else 31
    p, q, b = (F(l, 100), F(h, 100), F(sig, 100))
    mu = k - 1 if k <= 7 else 0
    # G(i) is the SQUARE of the profile coefficient. A zero degree
    # requests the limiting bound for all normalized degrees at least 31.
    def G(i):
        return F(11, 48)**(i*(i-2)) if ordinary else G2(d, i)
    if ordinary:
        y2 = F(48, 11)**(d-2)
        Xbase = G(k+1)
        extra = comb(d-1,k) * up(F(11,48)**(k*(d-k)), 2)
    else:
        y2 = dy2(d0)
        Xbase = G2(d0, k+1)
        extra = up(F(1, 2**(k*(d0-k))), 2) * (F(d-k,d) if d else 1)
    C = G(k+1)
    X = down(Xbase*y2**k*(b**2 if d0 < 2*k else 1)/q**2, 2*k)
    H = up(C**(k-1)*(q*b)**2/G(k)**k, 2*k)
    tot = up(C/G(k), 2)*b/p + extra
    if not d:
        tot += tail(k)
    val = F(mu)
    for i in range(k + 1, (d if d else 54) + 1):
        n = i - 1
        r = up(G(i) / (q * b) ** 2, 2 * n) / down(C / (q * b) ** 2, 2 * k)
        w = max((curve(a, mu * f, k, r, s / X if s else None) for a, f, s in groups(i, k)))
        val += F(ceilq(w * D), D)
    return tot + H * val


# Clique budgets in ranks at least three. Band endpoints are in hundredths.
def high_checks():
    ranges = [(46,50,100), (50,54,100), (54,58,100), (58,62,100),
              (62,64,100), (64,68,87), (68,73,82), (73,79,80),
              (79,87,69), (87,100,60)]
    for k in range(3, 11):
        best = max(estimate(k, d, 46, 100, 100, True) for d in range(k+1,12))
        check(best < 1, ("ordinary", k, best))
        check(ceilq(1000*best) == [887,517,335,261,233,155,94,50][k-3],
              ("ordinary table", k))
        print("Ordinary, rank", k, "per mille", ceilq(1000*best), flush=True)
    peaks = []
    for k in range(3, 11):
        best = F(0)
        for d in list(range(k + 1, 31)) + [0]:
            rr = ranges[:]
            if d and d <= 6:
                rr.append((64, 75, 100))
            if d and d <= 5:
                rr.append((75, 100, 100))
            for l, h, b in rr:
                v = estimate(k, d, l, h, b)
                check(v < 1, (k, d, l, h, b, v))
                best = max(v, best)
        peaks.append(ceilq(1000 * best))
        print('Normalized, rank', k, 'per mille', peaks[-1], flush=True)
    for k in range(11, 46):
        v = tail(k) + up(F(1, 2 ** k), 2) + F(100, 46) * up(G2(0, k + 1) / G2(0, k), 2)
        for i in range(k + 1, 55):
            v += crude(i, k) * (up(G2(0, i), 2 * (i - 1)) / down(G2(0, k), 2 * (k - 1))) ** (k - 1)
        check(v < 1, (k, v))
        peaks.append(ceilq(1000 * v))
    check(peaks[:8] == [980,820,743,762,827,754,641,456], "normalized table")
    check(max(peaks[8:]) == 815, "middle ranks")
    print('ranks 11 to 45 per mille', max(peaks[8:]))
    k = 46
    z = up(F(1, 2 ** (k - 1)), 2)
    v = 4 * (k + 1) * (k - 1) * F(9, 8) ** (k - 1) * z / (1 - z * (k + 2) / 2)
    check(v + up(F(1, 2 ** k), 2) + F(100, 46) * up(G2(0, k + 1) / G2(0, k), 2) < F(3, 10), 'large k')


def bands():
    return [(28, 100), (48, 82), (57, 68), (75, 64), (90, 55), (100, 50)]


# Edge and vertex estimates for sqrt(e) >= 100000.
def large_checks():
    tiny = F(1, 100000)
    q = F(27, 100000)
    check(100000**2 < dy2(27), 'cutoff')
    m = F(0)
    for hi, j in bands():
        hi, h = (F(hi, 100), F(j, 100))
        l = h - tiny
        if m:
            check(m / 6 * (1 - hi / (16 * l)) > h * (1 - l) ** 2 + h * h * q + q ** 3 / 6, ('vertices', m))
        else:
            check(2 * 27 * tiny ** 2 + 27 * q < 1, 'near bipartite')
        if h > F(64, 100):
            sig = {100: 60, 82: 69, 68: 87}[j]
            check(hi * hi * 30 <= F(sig ** 2 * 16, 10000), 'sigma for d>=6')
        nu = 6 if j == 50 else 0
        overhead = (h + tiny) * 27 * q / 2
        best = 0
        for a in range(1, 101) if nu else [100]:
            u, v = (F(a - 1, 100), F(a, 100))
            cost = 4 * hi / 6 - nu * hi ** 2 * u / 96 + h * h / (4 * l - 1) + overhead
            for i in range(4, 37):
                bound = up(G2(0, i) * v ** (2 * (i - 3)) / l ** 2, 2 * (i - 1))
                x = min(bound, h / (2 * (i - 2) * (4 * l - 1)))
                cost += h * x - (4 * l - 1) * (i - 2) * x * x
                check(nu * (h + F(i - 4, 3) * (bound + tiny)) <= 4, 'four-clique correction')
            b = up(G2(0, 37) / l ** 2, 72)
            check(nu * (h + F(33 * b + q, 3)) <= 4, 'four-clique tail')
            check(nu * q < 4, 'partial vertices')
            cost += 4 * h * b
            best = max(cost, best)
        print('rho', j, 'per mille', ceilq(1000 * best), flush=True)
        table = {100:686, 82:760, 68:780, 64:890, 55:972, 50:993}
        check(best < 1 and ceilq(1000*best) == table[j], ('edge estimate', j))
        m = hi


# The parameter X is 100 times the real tangent parameter. The output bounds X times J_i.
def cap_scaled(i, H, X):
    z = i - 2
    if i == 3:
        best = X
        if H:
            best = max(best, 2 * X - 100)
        for s in range(1, isqrt(H) + 1):
            for j in (0, 1):
                h = s * s + s * j + 1
                if h <= H:
                    best = max(best, (2 * s + j + 1) * X - h * 100)
        return best
    best = 0
    s = 1
    while s ** (i - 1) <= H:
        for j in range(z + 1):
            spare = H - (s + 1) ** j * s ** (z + 1 - j)
            if spare < 0:
                break
            u = s * (X - (z * s + j) * 100)
            for l in range(z):
                if s == 1 and l >= j:
                    break
                spare -= (s + 1) ** min(l, j) * s ** max(0, l - j)
                if spare < 0:
                    break
                u += max(0, X - (z + l * (s - 1) + min(j, l)) * 100)
            best = max(best, u)
        s += 1
    return best


def ceildiv(a, b):
    return -(-a // b)


def ceilroot(n, j):
    return 1 + floor_root(n - 1, j)


def minN(e, d, ordinary):
    if ordinary:
        return 1 + isqrt((48*e-1)//11)
    return 1 + isqrt((4 * d * e - 1) // (d - 1))


def nxt(d, k, u, v, ordinary):
    if ordinary:
        return 11*v*v//(48*u)
    return v * v * k * (d - k) // (2 * (k + 1) * (d - k + 1) * u)


def lo(d, ordinary):
    if ordinary:
        return ceildiv(48**(d-2),11**(d-2))
    return comb(d, 2) * 2 ** (d - 2)


def lower(d, k, l, z, ordinary):
    # Twice the exponent is a product of three integers, the third
    # being the sum of the first two.
    if ordinary:
        power = (k-l)*(d-k)*(d-l)//2
        return ceilroot(ceildiv(z**(d-k)*48**power,11**power),d-l)
    a = comb(d, k) ** (d - l) * z ** (d - k) * 2 ** ((k - l) * (d - k) * (d - l) // 2)
    return ceilroot(ceildiv(a, comb(d, l) ** (d - k)), d - l)


def highs(d, e, T, ordinary):
    if ordinary:
        return [1, 0, e, T] + [
            T**(i-2)*11**comb(i-2,2)//(e**(i-3)*48**comb(i-2,2))
            for i in range(4,d+1)]
    a = [1, 0, e, T]
    for i in range(4, d + 1):
        a.append(comb(d,i)*T**(i-2)*comb(d,2)**(i-3)
                 // (comb(d,3)**(i-2)*e**(i-3)*2**comb(i-2,2)))
    return a


def lvertex(d, e, n, T, A, elo):
    U = A * (n - A - d + 2) - e + sum(min(j,A) for j in range(1,d-1))
    if U >= 0:
        return 1
    if A < d - 2:
        return T + 1
    bot = 8 * elo * A - 3 * T
    if bot <= 0:
        return T + 1
    return max(1, ceildiv((comb(d - 1, 3) - A * U) * 8 * elo * A, bot))


def allowed(d, elo, ehi, T, A, ordinary):
    if not (10000 * A * A >= 46 ** 2 * ehi and A * A <= elo):
        return False
    if ordinary or d <= 5 or (d == 6 and 10000 * A * A <= 75 ** 2 * elo) or 10000 * A * A <= 64 ** 2 * elo:
        return True
    for ph, sig in [(68, 87), (73, 82), (79, 80), (87, 69), (100, 60)]:
        if 10000 * A * A <= ph ** 2 * elo:
            return 36 * T * T * d * (d - 1) * 10000 <= sig ** 2 * (d - 2) ** 2 * elo ** 3
    return False


# Here the result bounds 100 times X times J_i.
@lru_cache(None)
def cap(i, H, X):
    j = i - 2
    easy = X * X + 100 * X if i == 3 else X * X // (4 * j) + 100 * j * X
    if H > 14 ** (i - 1):
        return easy if i == 3 else min(easy, 100 * X * (j + floor_root(H, i - 1)))
    return min(easy, 100 * cap_scaled(i, H, X))


# The integers den, l and r encode lambda=l/den and nu=r/den.
def edgeOK(elo, d, A, B, T, L, Z, X):
    z = 3 * A + Z
    den = A * X * z
    l = (X + 100 * A) * z
    r = (X + 100 * A) * 3 if d >= 4 else 0
    u = l * T - r * L
    for i in range(3, d + 1):
        j = i - 2
        u += ceildiv(A * A * z * cap(i, B[i] // A, X), 100)
        u += max(0, den - j * l + comb(j, 2) * r) * min(A - 1, B[i])
        u += max(0, j * den - comb(j, 2) * l + comb(j, 3) * r)
    return u <= elo * den


def A_list(elo, ehi):
    an = 1 + isqrt((46 ** 2 * ehi - 1) // 10000)
    b = isqrt(elo)
    if b <= 25:
        return range(an, b + 1)
    fractions = (47,50,54,58,62,64,68,73,79,87,100)
    return sorted(a for a in {isqrt(elo*j*j//10000) for j in fractions} if a >= an)


# Each accepted box certifies all e in [elo,ehi] and all t in [bottom,T].
# A nonempty remainder is handled by splitting, then by direct construction.
def verify_box(d, elo, ehi, ordinary):
    n = minN(elo, d, ordinary)
    T = nxt(d, 2, n, ehi, ordinary)
    L = lower(d, 3, 2, elo, ordinary)
    boxes = []
    if T < L:
        return 0, boxes
    candidates = sorted(A_list(elo, ehi), reverse=True)
    while T >= L:
        bounds = highs(d, elo, T, ordinary)
        for A in candidates:
            if not allowed(d, elo, ehi, T, A, ordinary):
                continue
            t0 = max(lvertex(d, ehi, n, T, A, elo), L)
            if t0 > T:
                continue
            Z = max([0] + [(i-4)*(floor_root(bounds[i]//A,i-1)+1)
                           for i in range(5,d+1)])
            X = max(1, isqrt(90**2*T//A))
            for bottom in sorted({t0, max(t0, T*95//100)}):
                L4 = lower(d, 4, 3, bottom, ordinary) if d >= 4 else 0
                if edgeOK(elo, d, A, bounds, T, L4, Z, X):
                    boxes.append((bottom,T,A))
                    T = bottom-1
                    break
            else:
                continue
            break
        else:
            return T, boxes
    return 0, boxes


def cover(d, ordinary):
    stack = [(lo(d,ordinary), 10**10-1)]
    while stack:
        el, eh = stack.pop()
        if 20*eh < 21*el:
            t, boxes = verify_box(d, el, eh, ordinary)
            if t == 0 or el == eh:
                yield el, eh, boxes, t
                continue
        mid = (el+eh)//2
        stack.extend([(mid+1,eh), (el,mid)])


def extensions(prefix, d, c=F(48,11)):
    if len(prefix) == d+1:
        yield prefix
        return
    hi = prefix[-1]**2*c.denominator//(prefix[-2]*c.numerator)
    for x in range(1, hi+1):
        yield from extensions(prefix+(x,), d, c)


def direct(e, T, d, recount=False):
    n = minN(e,d,True)
    for t in range(lower(d,3,2,e,True), T+1):
        for a in extensions((1,n,e,t),d):
            for A in chain([isqrt(e)], range(1,n)):
                g = fits(a,A,True)
                if g:
                    confirm(a,g)
                    if recount:
                        count_edges(a, edges(g))
                    break
            else:
                g = None
            yield a, bool(g)


def run_finite(recount=False):
    for ordinary, counts in [
            (True, [583,609,618,511,454,413,370,329,286]),
            (False, [575,559,535,510,509,503,476,441,413,385,393,394,
                     394,391,380,359,330,294,250,199,144,92,49,17])]:
        exceptions = []
        for d, expected in enumerate(counts, 3):
            certified = singles = checked = 0
            for el, eh, boxes, rem in cover(d, ordinary):
                if not rem:
                    certified += 1
                    continue
                check(ordinary and el == eh and d <= 5, ("uncovered",d,el,eh))
                singles += 1
                for a, success in direct(el, rem, d, recount):
                    checked += 1
                    if not success:
                        exceptions.append(a)
            print("Ordinary" if ordinary else "Normalized", "degree", d,
                  "intervals", certified, "residual edges", singles,
                  "vectors", checked, flush=True)
            check(certified == expected, ("intervals",d,certified))
            extra = {3:(15,79),4:(121,11409),5:(189,104318)} if ordinary else {}
            check((singles,checked) == extra.get(d,(0,0)), ("direct",d))
        check(exceptions == ([(1,12,33,1)] if ordinary else []), exceptions)


def construct(a):
    """Use the proof for either flag hypothesis. Also try some other inputs."""
    d = len(a)-1
    if d < 1 or min(a) <= 0 or a[0] != 1:
        raise ValueError("expected a positive vector starting with 1")
    if d == 1:
        return [[], [(a[1], ())]]
    if tuple(a) == (1,12,33,1):
        raise ValueError("Twelve vertices and one triangle allow only 32 edges.")
    e = a[2]
    if d == 2:
        choices = [a[1]//2]
    elif e >= 10**10:
        j = next((p for u,p in bands() if 600**2*a[3]**2 <= u**2*e**3), None)
        if j is None:
            raise ValueError("triangle count outside the guaranteed range")
        choices = [isqrt(e*j*j//10000)]
    else:
        # A certified interval sometimes chooses A at its left endpoint.
        low = 1+isqrt((46**2*e-1)//10000)
        choices = chain([isqrt(e)], A_list(e,e), range(low,isqrt(e)+1))
        if d <= 5:
            # If N exceeds its minimum, keep enough vertices for a
            # realization with minimal N, using N=13 in the exceptional case.
            choices = chain(choices,range(1,min(a[1],minN(e,d,True)+1)))
    for A in choices:
        if A > 0:
            g = fits(a,A,True)
            if g:
                confirm(a,g)
                return g
    raise ValueError("construction unsuccessful for this input")


def squarefree_checks():
    """Validate the two short shadow lists and all seven integral pairs."""
    def shadow(r,t):
        if t == 0:
            return 0
        if r == 1:
            return 1
        n = r
        while comb(n+1,r) <= t:
            n += 1
        return comb(n,r-1)+shadow(r-1,t-comb(n,r))
    c = F(16,7)
    pairs = []
    for r, stop in [(3,20), (4,5)]:
        row = []
        for t in range(1,stop):
            h = shadow(r,t)-1
            row.append(h)
            for m in range(1,h+1):
                if m**r < c**comb(r,2)*t**(r-1):
                    continue
                bot = ceilroot(ceilq(c**comb(r-1,2)*m**(r-2)),r-1)
                top = int(m**2/(c*t))
                pairs.append((m,t,bot,top))
        print("Shadow minus one at rank",r,row)
    check(pairs == [(4,2,4,3),(5,3,4,3),(7,5,4,4),(8,6,5,4),
                    (12,12,6,5),(6,2,8,7),(8,3,10,9)], pairs)
    print("Seven tests",pairs)
    check(growth(3,2,19) == 14 and growth(4,3,351) == 380, "small examples")


def introductory_examples():
    """Count all cliques in the two graphs used at the beginning of the paper."""
    # K_{5,6} and a twelfth vertex with one neighbor on the left, two on the right.
    first = {(i, j) for i in range(1, 6) for j in range(6, 12)}
    first.update({(1, 12), (6, 12), (7, 12)})
    # K_{4,4,4} minus the three edges of a single triangle.
    second = {(i, j) for i in range(1, 13) for j in range(i+1, 13)
              if (i-1)//4 != (j-1)//4}
    second.difference_update({(1, 5), (1, 9), (5, 9)})
    for pairs, want in [(first, (1, 12, 33, 2)), (second, (1, 12, 45, 54))]:
        count_edges(want, pairs)


def examples():
    introductory_examples()
    for a,A in [((1,12,33,12,1),5), ((1,16,48,32,4),4)]:
        g = fits(a,A,True)
        confirm(a,g)
        count_edges(a, edges(g))
    for a in ((1,13,33,1), (1,12,33,12,1), (1,16,48,32,4)):
        count_edges(a, edges(construct(a)))
    for d in range(2,19):
        a = [5**(j*(d-j)) for j in range(d+1)]
        confirm(a, construct(a))
    for d in range(2, 18):
        a = [comb(d, j) * 2 ** (d // 2 * j - comb(j, 2)) for j in range(d + 1)]
        g = construct(a)
        confirm(a, g)
        if d <= 5:
            count_edges(a, edges(g))
    print('Graph checks passed.')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--part', choices=['all', 'shadows', 'higher', 'large', 'finite', 'examples'], default='all')
    parser.add_argument('--edges', action='store_true')
    parser.add_argument('--enumerate', action='store_true',
                        help='enumerate cliques in every successful direct test')
    parser.add_argument('vector', type=int, nargs='*')
    args = parser.parse_args()
    if args.vector:
        a = args.vector
        try:
            g = construct(a)
        except ValueError as exc:
            parser.error(str(exc))
        for k in range(1, len(a)):
            print('Color', k, g[k])
        if args.edges:
            for x, y in edges(g):
                print(x, y)
        return
    if args.part in ['all', 'shadows']:
        squarefree_checks()
        balanced_checks()
        for colored in [False, True]:
            shadow_checks(colored)
    if args.part in ['all', 'higher']:
        high_checks()
    if args.part in ['all', 'large']:
        large_checks()
    if args.part in ['all', 'finite']:
        run_finite(args.enumerate)
    if args.part in ['all', 'examples']:
        examples()
    print('All requested checks passed.')


if __name__ == '__main__':
    main()
