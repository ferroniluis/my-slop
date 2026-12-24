"""Exact finite verification for the sharp strengthening of Newton's inequalities.
Run with Python 3.9 or newer. Only the standard library is used.
All tests include equality at c = 3249/3100.
"""
from collections import Counter
from functools import lru_cache
from math import comb
from fractions import Fraction

P, Q = 3249, 3100                 # c = P/Q


@lru_cache(None)
def turan(d, k, n):
    """Number of k-cliques of the complete balanced d-partite graph on n vertices."""
    s, r = divmod(n, d)
    return sum(comb(r, i) * comb(d-r, k-i) * (s+1)**i * s**(k-i)
               for i in range(max(0, k-d+r), min(k, r)+1))


def growth(d, k, m):
    """Frankl-Furedi-Kalai maximum at rank k+1, given m faces of size k."""
    if m == 0:
        return 0
    if k == 1:
        return turan(d, 2, m)
    lo, hi = k, 2*k
    while turan(d, k, hi) <= m:
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (hi+lo)//2
        if turan(d, k, mid) <= m:
            lo = mid
        else:
            hi = mid
    return (turan(d, k+1, lo)
            + growth(d-1, k-1, m-turan(d, k, lo)))


def prefixes(d, k, m, w):
    """All possible integer prefixes for a_k=m and a_(k+1)=w."""
    if k == 1:
        if Q*m*m*comb(d, 2) >= P*w*d*d:
            yield (1, m, w)
        return
    low, here, high = (comb(d, j) for j in (k-1, k, k+1))
    # b_(k-1) <= b_k^2/(c b_(k+1)).
    top = (Q*m*m*low*high)//(P*w*here*here)
    e = k*(k-1)//2
    for p in range(top, 0, -1):
        # b_(k-1)^k >= c^e b_k^(k-1).
        if p**k * Q**e * here**(k-1) < P**e * m**(k-1) * low**k:
            break
        for prefix in prefixes(d, k-1, p, m):
            yield prefix + (w,)


def check():
    if not (P**35 * 2**4 > Q**35 * 3**4 and
            P**2 * 44**4 > Q**2 * 45**4 and P**132 > 22**2 * Q**132):
        raise ArithmeticError("Reduction to finite ranges failed")
    cases = Counter()
    survivors = []
    for k in range(1, 34):
        # S is the first integral part covered by the analytic estimate.
        S = 1
        while P**(k+1)*(2*S)**4 <= Q**(k+1)*(2*S+1)**4:
            S += 1
        for d in range(k+1, k+132):
            if P**(d-k) >= S*S*Q**(d-k):
                break
            cases["rank pairs"] += 1
            A, B = comb(d, k), comb(d, k+1)
            # Precompute constants in the two interval tests.
            e = k*(d-k)
            left1, right1 = Q**e, A*A * P**e
            e = k*(k+1)
            left2, right2 = P**e * A**(2*k+2), Q**e * B**(2*k)
            stack = [(A, A*S**k-1)]
            while stack:
                lo, hi = stack.pop()
                if hi**2 * left1 < right1:
                    cases["below the lower bound"] += 1
                    continue
                w = growth(d, k, lo)+1
                if w**(2*k) * left2 > hi**(2*k+2) * right2:
                    cases["below the first violation"] += 1
                    continue
                if lo < hi:
                    mid = (lo+hi)//2
                    stack.extend([(lo, mid), (mid+1, hi)])
                    cases["subdivisions"] += 1
                    continue
                cases[k] += 1
                for a in prefixes(d, k, lo, w):
                    survivors.append((d, k, a))
    for label in ("rank pairs", "subdivisions", "below the lower bound",
                  "below the first violation"):
        print(label, cases[label])
    print("singletons by rank", {j: cases[j] for j in range(1, 34) if cases[j]})
    print("surviving prefixes", survivors)
    if survivors != [(6, 3, (1, 8, 25, 38, 31))]:
        raise ArithmeticError("Unexpected set of prefixes")
    # A surviving prefix uses the smallest integer violating FFK at rank 3.
    # The third normalized inequality forces this to be the actual a_4.
    c = Fraction(P, Q)
    d, k, a = survivors[0]
    b = [Fraction(v, comb(d, j)) for j, v in enumerate(a)]
    if b[3]**2 != c*b[2]*b[4] or growth(6, 3, 38) != 30:
        raise ArithmeticError("The boundary value is wrong")
    tails = []
    for u in range(1, 1 + int(6*b[4]**2/(c*b[3]))):
        for v in range(1, 1 + int(Fraction(u, 6)**2/(c*b[4]))):
            t = b + [Fraction(u, 6), Fraction(v)]
            if min(t[j]**2/(t[j-1]*t[j+1]) for j in range(1, 6)) != c:
                raise ArithmeticError("Boundary ratios failed")
            tails.append((u, v))
    print("exceptional tails", tails)
    if tails != [(9, 1), (10, 1), (11, 1), (12, 1)]:
        raise ArithmeticError("Unexpected tails")
    if growth(3, 2, 19) != 14 or growth(4, 3, 351) != 380:
        raise ArithmeticError("Small examples failed")
    print("Verified.")


if __name__ == "__main__":
    check()
