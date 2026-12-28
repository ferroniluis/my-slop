#!/usr/bin/env python3
"""Independent verification by counting lattice points and interpolating.
Standard library only. Run python3 direct_count.py 45 for the six-cycle
example, and python3 direct_count.py 21 5 for the smaller example.
"""
from fractions import Fraction
from math import comb
from sys import argv


def count(t, m, r=3):
    # Coefficients of P, the inventory for a single block K_{r,r} minus a perfect matching.
    # First compute the axes by subtracting all configurations
    # with a strictly positive shortfall on both sides.
    def b(a):
        return comb(t-a+r-1, r-1)
    k = min(t, 2*r)
    axis = []
    for a in range(k+1):
        all_a = sum((-1)**i * comb(2*r, i) * comb(r*t+a-i*(t+1)+2*r-1, 2*r-1)
                    for i in range((r*t+a)//(t+1)+1))
        axis.append(all_a - r*sum(b(a+j)*b(j) for j in range(1, t-a+1)))
    P = [[r*b(i)*b(j) if i*j else axis[i+j]
          for j in range(k+1)] for i in range(k+1)]
    # N = (1-x)^(2r) (1-y)^(2r) P, modulo x^(t+1), y^(t+1).
    # In each variable the numerator has degree at most 2r.
    for _ in range(2):
        P = [[sum((-1)**h*comb(2*r, h)*row[j-h] for h in range(j+1))
              for j in range(k+1)] for row in zip(*P)]
    # H = P_original^m / ((1-x)(1-y)).  If E is the Euler operator,
    # U E(H) = V H, with U=(1-x)(1-y)N and
    # V=m(1-x)(1-y)E(N)+(2rm+1)(x+y-2xy)N.
    def N(i,j):
        return P[i][j] if 0 <= i <= k and 0 <= j <= k else 0
    terms = []
    for i in range(k+2):
        for j in range(k+2):
            if i+j == 0:
                continue
            shift = N(i-1,j)+N(i,j-1)
            s = N(i-1,j-1)
            u = N(i,j)-shift+s
            v = m*((i+j)*u+shift-2*s)+(2*r*m+1)*(shift-2*s)
            if u or v:
                terms.append((i,j,u,v+(i+j)*u))
    # Symmetry allows computation of one half of each antidiagonal.
    H = [[0]*(t+1) for _ in range(t+1)]
    H[0][0] = axis[0]**m
    for d in range(1, 2*t+1):
        co = [(a,b,w-d*u) for a,b,u,w in terms if a+b <= d]
        for i in range(max(d-t,0),d//2+1):
            j = d-i
            value = sum(c*H[i-a][j-b] for a,b,c in co if a <= i and b <= j)
            H[i][j], rem = divmod(value, d*axis[0])
            assert rem == 0 and H[i][j] >= 0
            H[j][i] = H[i][j]
    return sum(H[i][i] for i in range(t+1))


def interpolate(values):
    # Newton forward differences. [t^2] binom(t,j) = (-1)^j H_{j-1}/j.
    ell = quad = harmonic = Fraction()
    for j in range(1, len(values)):
        values = [b-a for a,b in zip(values, values[1:])]
        c = Fraction((-1)**j * values[0], j)
        ell -= c
        quad += c*harmonic
        harmonic += Fraction(1, j)
    return ell, quad


if __name__ == '__main__':
    m = int(argv[1]) if len(argv) > 1 else 45
    r = int(argv[2]) if len(argv) > 2 else 3
    assert m >= 1 and r >= 3
    values = []
    for t in range(2*r*m+2):
        values.append(count(t,m,r))
        if t % 20 == 0:
            print(f'counted through t={t}', flush=True)
    linear, quadratic = interpolate(values)
    print(f'linear    = {linear}')
    print(f'quadratic = {quadratic}')
    print(f'floor of quadratic = {quadratic.numerator // quadratic.denominator}')
    if (m, r) == (45, 3):
        assert -5907910125 < 10**6*quadratic < -5907910124
    if (m, r) == (21, 5):
        assert -4020953448 < 10**6*quadratic < -4020953447
