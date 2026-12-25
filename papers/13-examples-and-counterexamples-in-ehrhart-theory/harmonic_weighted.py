"""Finite inequalities in 'Magic positivity for the harmonic polytope'.

Use Python 3.9 or later. Only the standard library is needed.
All tests use integer arithmetic or rational arithmetic.
"""
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial as fac

J = 12
N = 325
K = 150
B = 650
TOL = Q(1, 10000)


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def times_linear(w, a, b):
    """First len(w) coefficients after multiplication by a + b x."""
    return [a*w[0]] + [a*y+b*x for x, y in zip(w, w[1:])]


def divide_one_plus_x(w):
    v = [w[0]]
    for x in w[1:]:
        v.append(x-v[-1])
    return v


def times_shift(w, c):
    return times_linear(w+[0], c, 1)


def A(m):
    """The polynomial A_m(N+x) in increasing order."""
    v, t = [1], [m+1]
    for j in range(1, m+1):
        v = times_shift(v, N-m-j)
        t = times_linear(t+[0], 2*N, 2)
        c = (-1)**j * comb(m, j) * (m+j+1)
        t = [a+c*b for a, b in zip(t, v)]
    return t


def check_ratios():
    prev = [1]
    for r in range(1, K+1):
        cur = A(r)
        p = [26*x-25*y for x, y in zip(times_shift(times_shift(prev, N), N),
                                         times_shift(cur, N-r))]
        require(min(p) >= 0, ('shifted polynomial', r))
        if r == K:
            for n in range(K, N):
                val = 0
                for c in reversed(p):
                    val = (n-N)*val+c
                require(val >= 0, ('initial values', n))
        prev = cur
    print('Forest ratio bound verified.', flush=True)


def first(a, d):
    """a! L_{a,d,0,j} for 0 <= j <= J."""
    w = [fac(a)//fac(d)]+[0]*J
    for k in range(1, d+1):
        w = times_linear(w, k, k-1)
    for _ in range(a-d):
        w = times_linear(w, 1, 1)
    return w


def terms(a, r, v):
    """Generate a! L_{a,s-1+i,i,j} for i >= 1. Here v=first(a,s-1)."""
    s = a+2-r
    for i in range(1, r):
        v = times_linear(divide_one_plus_x(v), i-1, i)
        require(all(x % (s-1+i) == 0 for x in v), ('division', a, r, i))
        v = [x//(s-1+i) for x in v]  # exact since s-1+i <= a
        yield i, v


@cache
def universal(a):
    """Return a! binom(a,j) U(a,j) for 0 <= j <= J."""
    r = a//2+1
    s = a+2-r
    v, w = first(a, s-1), first(a, a)
    values = [-v[j] if j % 2 else w[j] for j in range(J+1)]
    for i, raw in terms(a, r, v):
        bound = (2*i+1)*comb(r-1, i)
        for j in range(1+i%2, J+1, 2):
            values[j] -= raw[j]*bound
    return values


def U(a, j):
    return Q(universal(a)[j], fac(a)*comb(a, j))


def large_n():
    q, delta = Q(26, 25), Q(1, 160)
    margins = []
    for b in range(B):
        l, h = U(b+1, 1), U(b+2, 2)/2
        require(l <= 0, ('linear sign', b))
        if h <= 0:
            m = q*(l+q*h)
        elif 2*q*h+l-delta*h <= 0:
            m = q*(l+(q-delta)*h)
        else:
            m = -(l-delta*h)**2/(4*h)
        margin = 1+m+sum(min(U(b+j, j), 0)*q**j/fac(j) for j in range(3, J+1))
        require(margin > Q(19, 4000), ('large n', b))
        margins.append((margin, b))
    print('Large n verified. Minimum at b =', min(margins)[1], flush=True)


def forests():
    f = [[0]*(N+1) for _ in range(N)]
    f[0][0] = 1
    for n in range(1, N):
        for t in range(1, n+1):
            c = comb(n-1, t-1)*t**max(0, t-2)
            for r in range(1, n-t+2):
                f[n][r] += c*f[n-t][r-1]
    return f


def small_n(f):
    @cache
    def marked(n, r, i):
        """n F(n,r) B(n,r,i), with polynomials S marking i blocks."""
        if n < r+i or r <= i:
            return 0
        if i == 0:
            return n*f[n][r]
        num = sum(comb(n,t)*(t-1)*t**(t-2)*marked(n-t,r-1,i-1)
                  for t in range(2, n-r-i+3))
        require(num % i == 0, ('marking', n, r, i))
        return num//i

    @cache
    def sharp(n, a):
        """Worst conditional bound among feasible choices of r at level a."""
        ans = [Q(1)]*(J+1)
        if a > 2*n-2:
            return [Q(0)]*(J+1)
        for r in range(max(1, a+2-n), a//2+2):
            s = a+2-r
            v, w = first(a, s-1), first(a, min(a,n-1))
            values = [(-v[j] if j%2 else w[j])*n*f[n][r] for j in range(J+1)]
            for i, raw in terms(a, r, v):
                h = marked(n,r,i)
                for j in range(1+i%2,J+1,2):
                    values[j] -= raw[j]*h
            for j in range(min(a,J)+1):
                bound = Q(values[j], fac(a)*comb(a,j)*n*f[n][r])
                ans[j] = min(ans[j], bound)
        return ans

    def margin(n, b, caps, refined):
        def value(j):
            return sharp(n,b+j)[j] if refined else U(b+j,j)
        u,v = caps[b],caps[b+1]
        d = Q(2,n)
        l,h = value(1),value(2)/2
        require(l <= 0, ('linear sign', n, b))
        if h <= 0:
            m = u*(l+v*h)
        elif 2*u*h+l-d*h <= 0:
            m = u*(l+(u-d)*h)
        else:
            m = -(l-d*h)**2/(4*h)
        val = 1+m
        mult = u*v/2
        for j in range(3,J+1):
            mult *= caps[b+j-1]/j
            if mult == 0:
                break
            val += min(Q(0),value(j))*mult
        return val

    retries = []
    for n in range(2, N):
        scale = 10000
        p = [0]+[(scale*r*f[n][r+1]+f[n][r]-1)//f[n][r] for r in range(1,n+1)]
        caps = [Q(0)]*(2*n+J)
        for a in range(2*n-2):
            caps[a] = Q(max(p[r]+p[a+2-r] for r in range(max(1,a+2-n),a//2+2)),scale)
        for b in range(2*n-1):
            if margin(n,b,caps,False) <= TOL:
                val = margin(n,b,caps,True)
                require(val > Q(1,25), ('small n', n, b))
                retries.append((val,n,b))
    print('Small n verified.', len(retries), 'refinements. Minimum refined value at',
          min(retries)[1:], flush=True)


if __name__ == '__main__':
    check_ratios()
    large_n()
    small_n(forests())
    print('All checks passed.')
