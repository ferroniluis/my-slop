#!/usr/bin/env python3
"""Exact quadratic Ehrhart coefficient of the self-dual matroid M_m.
Usage: python3 check_bitransversal.py [m [block_rank]]
With no arguments, check the table and the smaller example in the note.
Only the Python standard library is needed. All comparisons use integers.
"""
from fractions import Fraction
from math import comb, lcm
import sys


class Poly(dict):
    """Integer polynomials in p,s with exponent pairs as keys."""
    def __init__(self, value=0):
        if isinstance(value, int):
            value = {(0, 0): value} if value else {}
        super().__init__((k, c) for k, c in value.items() if c)

    def __add__(self, other):
        out = self.copy()
        for k, c in Poly(other).items():
            out[k] = out.get(k, 0) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if isinstance(other, int):
            return Poly({k: other * v for k, v in self.items()})
        out = {}
        for (i, j), a in self.items():
            for (k, h), b in other.items():
                key = (i+k, j+h)
                out[key] = out.get(key, 0) + a*b
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        out = Poly(1)
        for _ in range(n):
            out = self * out
        return out

    def swap(self):
        return Poly({(j, i): c for (i, j), c in self.items()})


p = Poly({(1, 0): 1})
s = p.swap()


def independent(x, r):
    J = (comb(2*r, r)-r)*x**r*(1-x)**r
    return sum(comb(2*r, i)*x**i*(1-x)**(2*r-i) for i in range(r)) + J


def moments(m, r):
    """Return F(p) and W(p,s) in the note."""
    assert m >= 1 and r >= 3
    d = r*p**r*(1-p)**r
    d += sum((i-r)*comb(2*r, i)*p**i*(1-p)**(2*r-i) for i in range(r+1, 2*r+1))
    I = independent(p, r)
    J = (comb(2*r, r)-r)*p**r*(1-p)**r
    P = I**m
    F = m*d - (1-p)*(1-P) + p*independent(1-p, r)**m - p*(1-p)*J**m
    h = r*p**r*s**r
    K = I + I.swap() - 1 + h
    cross = m*(1-s)*((d-h)*I.swap()**(m-1) - d)
    W = (m*h + m*(m-1)*d*d.swap() + cross + cross.swap()
         + (1-p)*(1-s)*(1-P-P.swap()+K**m))
    assert sum(F.values()) == r*m+1
    assert W == W.swap() and all(i*j and i+j <= 2*r*m+2 for i, j in W)
    if m == 1:
        assert W == r*p**(r+1)*s**(r+1)
    return F, W


def coefficients(m, r=3):
    F, W = moments(m, r)
    n = 2*r*m+2
    # L^2 clears all denominators in the B recurrence, even at i+j=2n-2.
    L = lcm(*range(1, 2*n+1))
    H = [0]
    for j in range(1, 2*n):
        H.append(H[-1]+L//j)
    ell = sum(c*H[i-1] for (i, j), c in F.items())
    # row[j] = L^2 B_{i,j}, initially i = 0.
    row = [L*H[j]//(j+1) for j in range(2*n-1)]
    covariance = W - F*F.swap()
    total = 0
    for i in range(n):
        assert row[0] == L*H[i]//(i+1)
        total += sum(row[j]*covariance.get((i+1, j+1), 0) for j in range(n))
        row = [row[j]-row[j+1]+(L//(i+1))*(L//(j+1))
               for j in range(len(row)-1)]
    return Fraction(ell, L), Fraction(ell*ell-2*L*ell-2*total, 2*L*L)


if __name__ == '__main__':
    cases = ([(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 3)]
             if len(sys.argv) > 1 else [(1, 3), (2, 3), (44, 3), (45, 3), (46, 3), (21, 5)])
    for m, r in cases:
        linear, quadratic = coefficients(m, r)
        print(f'm={m}, block rank={r}, rank={r*m+1}, size={2*r*m+2}')
        print(f'linear    = {linear}')
        print(f'quadratic = {quadratic}')
        print(f'floor of quadratic = {quadratic.numerator // quadratic.denominator}', flush=True)
        if (m, r) == (45, 3):
            assert -5907910125 < 10**6*quadratic < -5907910124
        if (m, r) == (21, 5):
            assert -4020953448 < 10**6*quadratic < -4020953447
