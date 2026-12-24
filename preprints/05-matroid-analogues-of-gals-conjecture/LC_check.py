"""Exact checks for "Sharp log-concavity constants for balanced and flag face vectors".

Python 3.9 or later, standard library only.
    python3 LC_check.py
    python3 LC_check.py 1 12 33 12 1 --edges

With no vector, verify the balanced cubic case and the flag construction.
Given a vector, try to construct a balanced flag graph. Failure outside
the sufficient criterion does not exclude other realizations.

A group (w, (v_1,...,v_{i-1})) consists of w vertices of color i.
Each has as earlier neighbors the first v_j vertices in each color j<i.
The order of the groups within a color determines the vertex order.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt, prod


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def balanced_checks():
    """Theorem 1, degree three. Test the full range left by the proof."""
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
    lo, hi = 0, 1 << ((a.bit_length()+n-1)//n)
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**n <= a:
            lo = m
        else:
            hi = m
    return lo


def symmetric(v):
    row = [1]
    for x in v:
        row.append(0)
        for j in range(len(row)-1, 0, -1):
            row[j] += x*row[j-1]
    return row


def boxes(h, n):
    """Equitable product and mixed radix correction for h > 0."""
    s = floor_root(h, n)
    t = [s]*(n-1)
    for j in range(n-1):
        if (s+1)**(j+1)*s**(n-j-1) > h:
            break
        t[j] += 1
    yield s, tuple(t)
    rem = h-s*prod(t)
    for j, v in enumerate(t):
        rem, digit = divmod(rem, v)
        if digit:
            yield 1, tuple(t[:j]+[digit]+[1]*(n-2-j))
    check(rem == 0, "digit overflow")


@lru_cache(maxsize=50000)
def full(i, h):
    """Product P and clique numbers V_j outside the first color."""
    v = [0]*(i+1)
    if not h:
        return 0, v
    groups = list(boxes(h, i-1))
    for w, t in groups:
        for j, x in enumerate(symmetric(t), 1):
            v[j] += w*x
    check(v[i-1] == h, "wrong product sum")
    return prod(groups[0][1]), v


@lru_cache(maxsize=100000)
def layer(i, m, A):
    h, r = divmod(m, A)
    P, v = full(i, h)
    f = [0]+[v[k]+A*v[k-1] for k in range(1, i+1)]
    if r:
        for k in range(1, i+1):
            f[k] += comb(i-2, k-1)+(r*comb(i-2, k-2) if k >= 2 else 0)
    check(f[i] == m, "wrong top count")
    return A*P if h else r, f


def fits(a, A, output=False):
    rem = list(a)
    d = len(a)-1
    groups = [[] for _ in a] if output else None
    need = 1
    for i in range(d, 2, -1):
        if rem[i] < need:
            return False
        need, f = layer(i, rem[i], A)
        if output:
            h, r = divmod(rem[i], A)
            if h:
                groups[i] = [(w, (A,)+v) for w, v in boxes(h, i-1)]
            if r:
                groups[i].append((1, (r,)+(1,)*(i-2)))
        for k in range(1, i):
            rem[k] -= f[k]
    if not need <= rem[2] <= A*(rem[1]-A):
        return False
    if not output:
        return True
    b, r = divmod(rem[2], A)
    groups[1] = [(A, ())]
    if b:
        groups[2].append((b, (A,)))
    if r:
        groups[2].append((1, (r,)))
    if rem[1] > A+b+bool(r):
        groups[2].append((rem[1]-A-b-bool(r), (0,)))
    return groups


def confirm(a, groups):
    counts = [1]+[0]*(len(a)-1)
    for i, row in enumerate(groups[1:], 1):
        for w, t in row:
            check(len(t) == i-1 and w > 0, "bad group")
            for j, x in enumerate(t, 1):
                if x:
                    size, base = groups[j][0]
                    check(x <= size and all(u <= v for u, v in zip(t, base)),
                          "incomplete neighborhood")
            for k, u in enumerate(symmetric(t), 1):
                counts[k] += w*u
    check(counts == list(a), "incorrect face vector")


def construct(a):
    if len(a) < 2 or a[0] != 1 or min(a) < 1:
        raise ValueError("use positive integer entries starting with 1")
    if len(a) == 2:
        return [[], [(a[1], ())]]
    e = a[2]
    base = isqrt(25*e//36)
    for A in [max(base, 1), isqrt(e), a[1]//2]:
        if A and (groups := fits(a, A, True)):
            confirm(a, groups)
            return groups
    for A in range(min(a[1]-1, min_n(e)), 0, -1):
        if groups := fits(a, A, True):
            confirm(a, groups)
            return groups
    raise ValueError("construction did not find a graph. Other realizations may exist.")


def edges(groups):
    first = []
    pos = 1
    for row in groups[1:]:
        first.append(pos)
        for w, v in row:
            for start, n in zip(first, v):
                for a in range(start, start+n):
                    for b in range(pos, pos+w):
                        yield a, b
            pos += w


def count_edges(a, pairs):
    """Independent enumeration for small examples."""
    later = [set() for _ in range(a[1]+1)]
    for v, w in pairs:
        later[v].add(w)
    totals = [1]+[0]*(len(a)-1)
    def visit(C, k):
        for v in C:
            totals[k] += 1
            visit(C & later[v], k+1)
    visit(set(range(1, len(later))), 1)
    check(totals == list(a), "direct enumeration")


# Clique estimates for k >= 3. All radicals are rounded outwards.
C = F(48, 11)
Q = 10**10


@lru_cache(maxsize=None)
def root_pair(x, n):
    p = floor_root(x.numerator*Q**n//x.denominator, n)
    return F(p, Q), F(p+1, Q)


def upper(x, n):
    return root_pair(F(x), n)[1]


def lower(x, n):
    return root_pair(F(x), n)[0]


def up_power(x, a, b):
    return upper(F(x)**a, b)


M = {4: 15, 5: 7, 6: 4, 7: 3, 8: 2, 9: 2}


def charge(i, k, H):
    n, m = i-1, M.get(i, 1)
    r, w = comb(i-2, k-2), comb(i-2, k-1)
    delta = int(i == k+1)
    z = upper(C**(1-n*n), 2*n)
    beta = z*F(5, 3)
    const = upper(C**(-(k-2)*(i-k)), 2)
    amin = F(7*H, 10)
    def scale(u):
        return const*up_power(min(z, u/H), i-k, i-2)
    # h = 0
    best = scale(F(1))*max(r+delta+w/amin,
                           (r+delta+w)*up_power(1/amin, i-k, n))
    # h >= m^n
    g = 1+F(1, 8*m*m)
    def psi(j):
        return g**j+F(n-1, m)*(g+F(1, n*m))**(j-1)+F(1, m**j)
    best = max(best, const*up_power(z, i-k, i-2)*(
        r*psi(k-1)+delta*g**(k-1)+beta*w*psi(k)))
    # 1 <= h < m^n
    for h in range(1, m**n):
        P, v = full(i, h)
        a_inv = min(1/amin, beta/lower(h, n))
        b = v[k-1]+delta*P+(v[k]+w)*a_inv
        y = max(b/lower(h**(k-1), n), (b+r)/lower((h+1)**(k-1), n))
        best = max(best, scale(upper(h+1, n))*y)
    return best


def tail(k):
    z = upper(C**(1-k), 2)
    i = max(15, k+1)
    rho = z*F(i+1, i+1-k)
    check(rho < 1, "geometric ratio")
    return 5*F(9, 8)**k*i*comb(i-1, k-1)*z**(i-k)/(1-rho)


def ceiling(x):
    return -(-x.numerator//x.denominator)


def clique_checks():
    expected = {
        4: [717], 9: [932, 510], 19: [974, 630, 455],
        39: [960, 666, 535, 435, 430, 299, 807, 554, 372, 245, 159],
    }
    for H, last in [(4, 4), (9, 5), (19, 6), (39, 14)]:
        row = []
        for k in range(3, last):
            c = sum(charge(i, k, H) for i in range(k+1, last+1))
            if last == 14:
                c += tail(k)
            check(c < 1, "clique estimate")
            row.append(ceiling(1000*c))
        check(row == expected[H], ("table of clique bounds", H, row))
        print("H =", H, "upper bounds in thousandths", row, flush=True)
    check(tail(14) < F(38, 100), "large rank")


# Finite checks for vertices and edges. In cap_scaled the tangent parameter
# is x = X / D. The return value has been multiplied by X.
D = 100


def cap_scaled(i, H, X):
    z = i-2
    if i == 3:
        best = X  # includes the prefix in case h_3 = 0
        if H:
            best = max(best, 2*X-D)
        for s in range(1, isqrt(H)+1):
            for j in (0, 1):
                h = s*s+s*j+1
                if h <= H:
                    best = max(best, (2*s+j+1)*X-h*D)
        return best
    best = 0
    s = 1
    while s**(i-1) <= H:
        for j in range(z+1):
            spare = H-(s+1)**j*s**(z+1-j)
            if spare < 0:
                break
            u = s*(X-(z*s+j)*D)
            for l in range(z):
                if s == 1 and l >= j:
                    break
                spare -= (s+1)**min(l, j)*s**max(0, l-j)
                if spare < 0:
                    break
                u += max(0, X-(z+l*(s-1)+min(j, l))*D)
            best = max(best, u)
        s += 1
    return best


def edge_bound(e, d, A, bounds, T):
    """Check all triangle counts t <= T using one tangent parameter."""
    X = max(1, isqrt(D*D*T//A))
    u = X*comb(d-1, 2)
    for i in range(3, d+1):
        u += A*cap_scaled(i, bounds[i]//A, X)
        u += max(0, X-(i-2)*D)*min(A-1, bounds[i])
    return A*(e*X-u) >= T*(A*D+X)


def next_count(u, v):
    return 11*v*v//(48*u)


def min_n(e):
    return 1+isqrt((48*e-1)//11)


def ceilings(e, n, T, d):
    a = [1, n, e, T]
    for i in range(4, d+1):
        j = comb(i-2, 2)
        a.append((T**(i-2)*11**j)//(e**(i-3)*48**j))
    return a


def first_A(e, d):
    return max(d-2, 1+isqrt((49*e-1)//100))


def block(b, d):
    """Simultaneously certify b^2 <= e < (b+1)^2."""
    lo, hi = b*b, b*b+2*b
    n = min_n(lo)
    T = next_count(n, hi)
    bounds = ceilings(lo, n, T, d)
    for A in range(first_A(hi, d), b+1):
        if A*(n-A-d+2) >= hi and edge_bound(lo, d, A, bounds, T):
            return True
    return False


def remaining(e, d, a):
    """All t greater than the returned value have been certified."""
    n, T = a[1], a[3]
    t = T
    for A in range(first_A(e, d), isqrt(e)+1):
        u = A*(n-A-d+2)-e
        L = 1
        if u < 0:
            den = 48*A*e-11*T
            check(den > 0, "vertex estimate")
            L = ((comb(d-1, 3)-A*u)*48*A*e+den-1)//den
        if L <= t and edge_bound(e, d, A, a, t):
            t = L-1
            if t == 0:
                return 0
    return t


def extensions(prefix, d):
    if len(prefix) == d+1:
        yield prefix
        return
    for z in range(1, next_count(*prefix[-2:])+1):
        yield from extensions(prefix+(z,), d)


def finite_checks():
    expected = {
        3: (233, 31, 241, 1), 4: (222, 220, 49700, 0),
        5: (199, 406, 1317674, 0), 6: (180, 8, 13085, 0),
        7: (166, 0, 0, 0), 8: (165, 0, 0, 0), 9: (83, 0, 0, 0),
    }
    exceptions = []
    for d in range(3, 10):
        before = len(exceptions)
        directly = blocks = pairs = 0
        for b in range(1, 256):
            if (b*b+2*b)*11**(d-2) < 48**(d-2):
                continue
            if block(b, d):
                blocks += 1
                continue
            for e in range(b*b, b*b+2*b+1):
                n = min_n(e)
                T = next_count(n, e)
                a = ceilings(e, n, T, d)
                if not a[d]:
                    continue
                t0 = remaining(e, d, a)
                if not t0:
                    continue
                # Interpolation between a_2 and a_d gives a lower bound on t.
                j = d-3
                low = 1+floor_root((48**(j*(d-2))*e**(2*j)-1)//
                                   11**(j*(d-2)), 2*(d-2))
                if low > t0:
                    continue
                pairs += 1
                for t in range(low, t0+1):
                    for v in extensions((1, n, e, t), d):
                        directly += 1
                        if fits(v, b):
                            continue
                        if not any(fits(v, A) for A in range(1, n)):
                            exceptions.append(v)
        observed = (blocks, pairs, directly, len(exceptions)-before)
        check(observed == expected[d], ("finite table", d, observed))
        print("degree", d, "blocks", blocks, "remaining edge counts", pairs,
              "individual vectors", directly, flush=True)
    check(exceptions == [(1, 12, 33, 1)], ("exceptions", exceptions))
    print("Flag exception:", exceptions[0])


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


def verify():
    introductory_examples()
    balanced_checks()
    clique_checks()
    finite_checks()
    for a in ((1, 13, 33, 1), (1, 12, 33, 12, 1), (1, 9, 9, 1),
              (1, 25, 125, 125, 25, 1), (1, 15, 50, 25)):
        count_edges(a, edges(construct(a)))
    for d in range(2, 18):
        a = [5**(i*(d-i)) for i in range(d+1)]
        construct(a)
    print("All checks passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("a", nargs="*", type=int)
    parser.add_argument("--edges", action="store_true")
    args = parser.parse_args()
    if not args.a:
        verify()
    else:
        if args.a == [1, 12, 33, 1]:
            parser.error("A graph with 12 vertices and just one triangle has at most 32 edges.")
        try:
            groups = construct(args.a)
        except ValueError as exc:
            parser.error(str(exc))
        good = all(11*v*v >= 48*u*w for u, v, w in zip(args.a, args.a[1:], args.a[2:]))
        print("Meets the 48/11 bound:", good)
        for i, g in enumerate(groups[1:], 1):
            print("Color", i, g)
        if args.edges:
            for a, b in edges(groups):
                print(a, b)
