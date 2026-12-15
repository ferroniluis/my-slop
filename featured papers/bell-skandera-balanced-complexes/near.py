"""Finite last-layer test for b < 196. Python 3.9+, standard library.
Run as python near.py [first_degree [last_degree]].

The four counts record U < L, F(U) < Q + 1, the link test, and bisection.
All decisions use integers. Floating point suggests search starting indices.
"""
from functools import lru_cache
from math import comb, isqrt
from sys import argv


@lru_cache(None)
def T(d, k, n):
    """Number of k-cliques in the Turan graph with d colors and n vertices."""
    if k == 0:
        return 1
    if n < k:
        return 0
    m, r = divmod(n, d)
    return sum(comb(r, j)*comb(d-r, k-j)*(m+1)**j*m**(k-j)
               for j in range(max(0, k-d+r), min(k, r)+1))


@lru_cache(None)
def K(d, k, x):
    """Colored Kruskal-Katona raising operator."""
    if k == 1:
        return T(d, 2, x)
    if x == 0:
        return 0
    h = int(d*(x/comb(d, k))**(1/k))
    while T(d, k, h+1) <= x:
        h += 1
    while T(d, k, h) > x:
        h -= 1
    return T(d, k+1, h)+K(d-1, k-1, x-T(d, k, h))


def bound(d, n):
    """Smallest integer compatible with the lower bounds on b."""
    m, r = divmod(n, d)
    t = m*(m-1)
    v = min(r, d-r)
    b = d//2+1
    if t >= 6:
        b = max(b, (3*d-3+max(2*t, 3*t-21))//6+1)
    if d >= 7 or (d >= 4 and v):
        b = max(b, (7*d-4*v+7)//8)
    return b


def refine(d, k, n, L, Ufloor):
    """Bisect 0 <= y <= n/d. Keep integral X=P_k(y) in [L, Ufloor]."""
    c = comb(d, k)
    f = comb(d, k+1)

    def split(a, s):
        # The interval is [a, a+n]/(d*s).
        B = (d*s)**k
        e = c*a**(k-1)*(k*n*s-(k-1)*a)
        lo = max(L, (e+B-1)//B)
        g = (a+n)**(k-1)
        hi = min(Ufloor, c*g*(k*n*s-(k-1)*(a+n))//B)
        if lo > hi:
            return
        if f*g*(a+n)*((k+1)*n*s-k*(a+n)) < (K(d, k, lo)+1)*B*d*s:
            return
        if s.bit_length() > 300:
            raise ArithmeticError((d, k, n, lo, hi))
        split(2*a, 2*s)
        split(2*a+n, 2*s)

    split(0, 1)


def verify(d):
    count = [0]*4
    for n in range((5*d+2)//3, 21*d):
        b = bound(d, n)
        if b >= 196:
            continue
        r = n%d
        s = 2**24
        z = isqrt((r*(d-r)+2*d*b)*s*s//(d-1))
        w = n*s-z
        if w <= 0:
            continue
        # Y = w/(d*s) bounds the smaller root in the extremal vector.
        m = (n-1)//d
        L0, L = 1, n-1
        B, ypow, c = d*s, 1, d
        stop = min(d, 2+3*(d-1)*n//(d*b)) if b >= 40 else d
        for k in range(2, stop):
            # L = T(d,k,n-1), Q = T(d,k+1,n-1), via the generating function.
            Q = ((n-1-(k-1)*(2*m+1))*L+m*(m+1)*(d-k+2)*L0)//k
            L0, L = L, Q
            Q = ((n-1-k*(2*m+1))*L+m*(m+1)*(d-k+1)*L0)//(k+1)
            B *= d*s
            ypow *= w
            c = c*(d-k+1)//k
            # X/B = U, D/B = U-L, A/(B*d*s) = F(U).
            X = c*ypow*(n*s+(k-1)*z)
            D = X-B*L
            if D < 0:
                count[0] += 1
                continue
            A = (c*(d-k)//(k+1))*ypow*w*(n*s+k*z)
            if A < (Q+1)*(B*d*s):
                count[1] += 1
                continue
            # Test a complete link on h vertices. Correct the initial
            # estimate so that even the recorded counts are reproducible.
            den = B*comb(d-1, k-1)
            target = D*(d-1)**(k-1)
            h = int((d-1)*(D/den)**(1/(k-1)))-1
            while (h+2)**(k-1)*den <= target:
                h += 1
            while (h+1)**(k-1)*den > target:
                h -= 1
            if (h >= k-1 and T(d-1, k-1, h+1)*B <= D and
                    A < (Q+T(d-1, k, h)+1)*B*d*s):
                v = h-1-(h-1)//(d-1)
                if (d*v <= (d-2)*n and
                        c*v**(k-1)*(k*n*(d-2)-(k-1)*d*v) <= L*d*(d-2)**k):
                    count[2] += 1
                    continue
            refine(d, k, n, L, X//B)
            count[3] += 1
    T.cache_clear()
    K.cache_clear()
    return count


if __name__ == "__main__":
    lo = int(argv[1]) if len(argv) > 1 else 3
    hi = int(argv[2]) if len(argv) > 2 else 391
    total = [0]*4
    for d in range(lo, hi+1):
        a = verify(d)
        print(d, *a, flush=True)
        total = [i+j for i, j in zip(total, a)]
    print('total', *total)
