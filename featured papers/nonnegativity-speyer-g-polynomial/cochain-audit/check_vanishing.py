#!/usr/bin/env python3
"""Exact tests of the weighted cochain identities in §§5–6 of Speyer_cochains.

Run with Python 3.9+ and SymPy, e.g. python check_vanishing.py.
All computations, including certificates of strict convexity, are rational.

Here C is a tropical plane curve with a triangular cycle and one balancing
ray at each corner. Z = C × R_t and W = Z × R_q are auxiliary balanced
complexes. They allow tests with nonzero harmonic 1-cochains below top
degree, which the theorem rules out on the actual slices. These tests check
local algebra. They do not prove the theorem or test its maximum principle.
"""

from itertools import combinations
from math import gcd

from sympy import Matrix, Rational, diag, eye, zeros


# Homogeneous coordinates are (x,y,t,q,height). The first six generators
# are finite points at the two t levels, in counterclockwise order.
CORNERS = [(0, 0), (3, 0), (0, 3)]
RAYS = [(-1, -1), (2, -1), (-1, 2)]
V = [Matrix([x, y, t, 0, 1]) for t in (-1, 4) for x, y in CORNERS]
V += [Matrix([x, y, 0, 0, 0]) for x, y in RAYS]
V += [Matrix([0, 0, t, q, 0]) for t, q in [(1, 0), (-1, 0), (0, 1), (0, -1)]]
A = Matrix([0, 0, 0, 0, 1, 2] + [Rational(103 + i, 2) for i in range(7)])
CUTS = [Matrix([max(v[2] - s*v[4], 0) for v in V]) for s in (-1, 4)]


def columns(face):
    return Matrix.hstack(*(V[i] for i in face))


def volume(face):
    """Lattice volume in the saturated span, via maximal minors."""
    mat = columns(face)
    return gcd(*(mat.extract(rows, range(len(face))).det()
                 for rows in combinations(range(5), len(face))))


def extend(face, i):
    return tuple(sorted(face + (i,)))


def outside(face):
    return [i for i in range(len(V)) if i not in face]


def incidence(simplex, face):
    """Give every bounded simplex its increasing vertex orientation."""
    return (-1)**simplex.index(next(i for i in simplex if i not in face))


def check_support(face):
    """Exhibit a linear support for A at a maximal homogenized cone.

    At height one it has the form
        b0 + (b1-b0)x/3 + (b2-b0)y/3 + u(t+1) + v q.
    For a proper subcone, strictness follows by lowering its omitted
    generators by a sufficiently small amount using linear independence.
    """
    vertical = [i for i in range(3) if i in face and i+3 in face]
    if vertical:
        i = vertical[0]
        u = (A[i+3] - A[i])/5
    elif 9 in face or 10 in face:
        u = A[9] if 9 in face else -A[10]
    else:
        u = -1 if min(face) < 3 else 1
    v = A[11] if 11 in face else -A[12] if 12 in face else 0
    b = [min(A[i], A[i+3]-5*u) - int(i not in face and i+3 not in face)
         for i in range(3)]
    for i in range(3):
        if i+6 in face:
            b[(i+1) % 3] = b[(i+2) % 3] = b[i] - 3*A[i+6]/2
    x = Matrix([(b[1]-b[0])/3, (b[2]-b[0])/3, u, v, b[0]+u])
    assert all(x.dot(V[i]) == A[i] for i in face)
    assert all(x.dot(V[i]) < A[i] for i in outside(face))


class Complex:
    """Cells, weights, coboundaries and local matrices in the draft's conventions."""

    def __init__(self, top):
        d = self.d = len(top[0]) - 1
        # Ignore faces at infinity. A remaining cell is bounded iff all
        # its indices are less than six.
        self.cells = [sorted({F for T in top for F in combinations(sorted(T), p+1)
                              if min(F) < 6}) for p in range(d+1)]
        self.bounded = [[F for F in cells if max(F) < 6] for cells in self.cells]
        self.ext = {F: [i for i in outside(F) if extend(F, i) in self.cells[p+1]]
                    for p in range(d) for F in self.cells[p]}
        for T in self.cells[-1]:
            check_support(T)

        self.m = {F: Rational(1, volume(F)) for F in self.cells[d]}
        self.lam = {}
        for p in reversed(range(d)):
            for F in self.cells[p]:
                indices = self.ext[F]
                total = columns(indices)*Matrix([self.m[extend(F, i)] for i in indices])
                # Solvability and uniqueness test balancing in the full
                # homogeneous lattice, including its last coordinate.
                coeffs, params = columns(F).gauss_jordan_solve(total)
                assert not params.rows
                self.lam[F] = coeffs
                self.m[F] = self.cut(F, A)
                assert self.m[F] > 0

        self.delta = []
        for p in range(d):
            low, high = self.bounded[p:p+2]
            self.delta.append(Matrix(len(high), len(low), lambda i, j:
                              incidence(high[i], low[j]) if set(low[j]) < set(high[i]) else 0))
        self.mass = [diag(*(self.m[F] for F in faces)) for faces in self.bounded]

    def cut(self, F, h):
        return (sum(self.m[extend(F, i)]*h[i] for i in self.ext[F])
                - self.lam[F].dot([h[i] for i in F]))

    def energy(self, p, c, h):
        return sum(c[k]**2*self.cut(F, h) for k, F in enumerate(self.bounded[p]))

    def check_harmonic(self, p, c):
        assert (self.delta[p]*c).is_zero_matrix
        if p:
            assert (self.delta[p-1].T*self.mass[p]*c).is_zero_matrix

    def matrix(self, F):
        def entry(i, j):
            if i == j:
                P = extend(F, i)
                return -self.lam[P][P.index(i)]
            return self.m.get(extend(extend(F, i), j), 0)
        return Matrix([[entry(i, j) for j in self.ext[F]] for i in self.ext[F]])

    def heights(self, F, h):
        # Subtract one linear extension of the height on F.
        x = columns(F).T.gauss_jordan_solve(Matrix([h[i] for i in F]))[0]
        x = x.subs({v: 0 for v in x.free_symbols})
        return Matrix([h[i] - x.dot(V[i]) for i in self.ext[F]])

    def G(self, p, F):
        """Matrix sending a bounded p-cochain to its signed values above F."""
        faces = self.bounded[p]
        out = zeros(len(self.ext[F]), len(faces))
        for row, i in enumerate(self.ext[F]):
            if i < 6:
                P = extend(F, i)
                out[row, faces.index(P)] = incidence(P, F)
        return out

    def check_squares(self):
        # Test the entire quadratic form, including off-diagonal signs.
        for p in range(1, self.d):
            gram = self.delta[p].T*self.mass[p+1]*self.delta[p]
            for F in self.bounded[p-1]:
                G = self.G(p, F)
                gram += G.T*self.matrix(F)*G
            assert gram.is_zero_matrix


def cross_q(cells):
    """Product with the q line subdivided at zero."""
    return [T + (j,) for T in cells for j in (11, 12)]


def wind(F):
    """Pull back the cochain +1 on each counterclockwise edge of C."""
    i, j = F
    return [0, 1, -1][(j-i) % 3]


def check_translation(Z):
    for p in (0, 1):
        c = Matrix([wind(F) if p else 1 for F in Z.bounded[p]])
        Z.check_harmonic(p, c)
        for i in range(6):
            assert Z.energy(p, c, eye(len(V))[:, i]) == 0
        energies = [Z.energy(p, c, h) for h in CUTS]
        assert energies == ([156, 156] if p == 0 else [1, 1])
        print(f"Translation p={p}: six finite hats vanish, energies {energies}")


def check_cut(W, Y, h):
    # Include the unbounded faces and all faces with zero weight on Y.
    count = 0
    for p in range(W.d):
        for F in W.cells[p]:
            assert W.cut(F, h) == Y.m.get(F, 0)
            count += 1
    assert count == 111
    print(f"Cut identity checked on {count} proper faces")


def check_opposite(W, Y, h, p, c, closed=True):
    """Solve the filling equation and test every term in the expansion."""
    D = W.delta[p]
    M = W.mass[p+1]
    source = dict(zip(Y.bounded[p], c))
    rhs = Matrix([source.get(F, 0)*Y.m.get(F, 0) for F in W.bounded[p]])
    x = (D.T*M*D).gauss_jordan_solve(rhs)[0]
    b = D*x.subs({v: 0 for v in x.free_symbols})
    assert D.T*M*b == rhs
    assert (W.delta[p+1]*b).is_zero_matrix and not b.is_zero_matrix

    squares = mixed = total = 0
    for F in W.bounded[p]:
        Q, hf, af = W.matrix(F), W.heights(F, h), W.heights(F, A)
        g = W.G(p+1, F)*b
        cf = source.get(F, 0)
        z = cf*hf - g
        assert Q*hf == Matrix([Y.m.get(extend(F, i), 0) for i in W.ext[F]])
        assert hf.dot(Q*af) == Y.m.get(F, 0)
        assert hf.dot(Q*hf) == (Y.cut(F, h) if F in Y.m else 0)
        assert z.dot(Q*af) == 0 and z.dot(Q*z) <= 0
        squares += g.dot(Q*g)
        mixed += cf*hf.dot(Q*g)
        total += z.dot(Q*z)

    b_on_Y = Matrix(len(Y.bounded[p+1]), 1,
                    lambda i, _: b[W.bounded[p+1].index(Y.bounded[p+1][i])])
    energy = Y.energy(p, c, h)
    assert mixed == (Y.delta[p]*c).dot(Y.mass[p+1]*b_on_Y)
    assert squares == 0 and total == energy - 2*mixed <= 0
    if closed:
        assert (Y.delta[p]*c).is_zero_matrix
        assert mixed == total == energy == 0
        assert sum(k != 0 for k in b) == 6
        print(f"Opposite p={p}: six nonzero filling entries, mixed=squares=E=total=0")
    else:
        assert not (Y.delta[p]*c).is_zero_matrix
        assert mixed != 0 and energy > 0 and total < 0
        print(f"Nonclosed control p={p}: mixed={mixed}, E={energy}, total={total}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all checks are enabled.")
    # Split the bounded rectangles by the diagonal from i+3 to j.
    edges = list(combinations(range(3), 2))
    top = []
    for i, j in edges:
        top.extend([(i, i+3, j), (i+3, j+3, j), (i, j, 10), (i+3, j+3, 9)])
    for i in range(3):
        top.extend([(i, i+3, i+6), (i, i+6, 10), (i+3, i+6, 9)])
    Z, W = Complex(top), Complex(cross_q(top))
    # h = (t+1)_+ + (t-4)_+. Its divisor Y consists of two copies of C × R_q.
    Y_top = cross_q([(i+s, j+s) for s in (0, 3) for i, j in edges]
                    + [(i+s, i+6) for s in (0, 3) for i in range(3)])
    Y = Complex(Y_top)
    h = CUTS[0] + CUTS[1]
    for name, X in [('Z', Z), ('W', W), ('Y', Y)]:
        X.check_squares()
        volumes = sorted({volume(F) for F in X.cells[-1]})
        print(f"{name}: cells {list(map(len, X.cells))}, bounded "
              f"{list(map(len, X.bounded))}, top volumes {volumes}")
    check_translation(Z)
    check_cut(W, Y, h)
    for p in (0, 1):
        # The two components have opposite constant or winding cochains.
        c = Matrix([(-1 if F[0] >= 3 else 1)*(wind(F) if p else 1)
                    for F in Y.bounded[p]])
        Y.check_harmonic(p, c)
        check_opposite(W, Y, h, p, c)

    # Negative control for the mixed term. Add the horizontal divisor q=0.
    # This puts every bounded triangle of W in the new divisor. Choose c
    # satisfying the orthogonality condition but deliberately not closed.
    J = Complex(Y_top + top)
    J.check_squares()
    assert J.bounded[1] == W.bounded[1]
    h2 = h + Matrix([max(0, v[3]) for v in V])
    check_cut(W, J, h2)
    unit = eye(len(W.bounded[2]))[:, 0]
    c = J.mass[1].inv()*W.delta[1].T*W.mass[2]*unit
    check_opposite(W, J, h2, 1, c, closed=False)
    print("All checks passed.")


if __name__ == "__main__":
    main()
