"""Exact test of Proposition 3.1 for T_3 and p=1 on four labelled matroids.

Run with Python 3.10+ and no extra packages. The default runs all four cases.
Use --quick to skip Vamos. The script constructs the cells from pairs of flags,
then solves the linear conditions on one-forms directly. It does not use the
maximum principle, the loss calculation, or the marked-block argument.

The ground set is 0,...,n-1 and w_e = 100**e, considered modulo constants.
These weights preclude a signed cycle relation on any subset of the edges.
The numbers reported are dimensions of spaces of forms, successively imposing
verticality, then the end condition, then the common ambient lifts at walls.
"""
from argparse import ArgumentParser
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import gcd


# Each list of strings specifies ALL rank-sized nonbases. The last tuple
# records (facets, walls, vertical, vertical + ends, all constraints).
CASES = [
    ("U(3,6)", 6, 3, [], (419, 444, 128, 56, 0)),
    ("M(K4)", 6, 3, ["013", "024", "125", "345"], (207, 204, 67, 17, 0)),
    ("Fano", 7, 3, ["012", "034", "056", "135", "146", "236", "245"],
     (643, 695, 242, 112, 0)),
    ("Vamos", 8, 4, ["0123", "0145", "0167", "2345", "2367"],
     (3790, 4570, 1353, 781, 0)),
]


def flags(E, bases):
    """Enumerate flags by adjoining flats one rank at a time."""
    @lru_cache(None)
    def rank(S):
        return max(len(S & B) for B in bases)

    def visit(F):
        if F == E:
            yield ()
            return
        covers = {frozenset(j for j in E if rank(F | {i, j}) == rank(F | {i}))
                  for i in E - F}
        for G in covers:
            for tail in visit(G):
                yield (G - F,) + tail

    return list(visit(frozenset()))


def potentials(n, x, y, I, w):
    """Write all block potentials as val[i] + z[component[i]].

    Use a_i=x_i and b_j=lambda-y_j where lambda is the common minimum.
    An edge e in I imposes b_{y(e)}-a_{x(e)}=w_e. A forest with n-3
    edges on the n block vertices has three components. Any cycle would
    violate the chosen weights. Set z[0]=0 to remove the common shift.
    """
    adj = [[] for _ in range(n)]
    for e in I:
        adj[x[e]].append((y[e], w[e]))
        adj[y[e]].append((x[e], -w[e]))
    comp, val = [-1]*n, [0]*n
    m = 0
    for start in range(n):
        if comp[start] >= 0:
            continue
        if m == 3:
            return None
        comp[start] = m
        stack = [start]
        while stack:
            i = stack.pop()
            for j, diff in adj[i]:
                if comp[j] < 0:
                    comp[j], val[j] = m, val[i] + diff
                    stack.append(j)
                elif val[j] != val[i] + diff:
                    return None
        m += 1
    assert m == 3
    return comp, val


def region(inequalities, comp, val):
    """Return feasible differences and actual wall labels, or None.

    Write the strict constraints as z_i - z_j > a. Feasibility is equivalent
    to negative total weight around every cycle (increase all weights by
    a sufficiently small epsilon and take longest paths). Only loops, pairs
    and triangles can be simple cycles. Equality on one edge defines a
    wall if no parallel or two-edge path imposes an equal or stronger bound.
    """
    bounds = {}
    labels = {}
    for u, v, a, label in inequalities:
        i, j = comp[u], comp[v]
        a += val[v] - val[u]
        if i == j:
            if a >= 0:
                return None
            continue
        if (i, j) not in bounds or a > bounds[i, j]:
            bounds[i, j], labels[i, j] = a, [label]
        elif a == bounds[i, j]:
            labels[i, j].append(label)
    walls = []
    for (i, j), a in bounds.items():
        k = 3 - i - j
        if (j, i) in bounds and a + bounds[j, i] >= 0:
            return None
        if ((j, k) in bounds and (k, i) in bounds
                and a + bounds[j, k] + bounds[k, i] >= 0):
            return None
        if (i, k) in bounds and (k, j) in bounds and a <= bounds[i, k] + bounds[k, j]:
            continue
        walls.append(labels[i, j])
    assert len(walls) >= 2 and all(len(row) == 1 for row in walls)
    return bounds, [row[0] for row in walls]


def annihilator(rows):
    """Basis for linear forms on the z-plane vanishing on each supplied row."""
    if not rows:
        return [(1, 0), (0, 1)]
    a, b = rows[0]
    assert a or b
    if any(a*y != b*x for x, y in rows[1:]):
        return []
    return [(-b, a)]


def local_forms(n, x, y, comp, bounds):
    """Tangent columns in V^2 and the surviving local coefficients."""
    def diff(i, j):
        return tuple(int(comp[i] == h) - int(comp[j] == h) for h in (1, 2))

    # Coordinates on each copy of V are differences from the last element.
    # Since y_j=lambda-b_j, the order in the second difference reverses.
    T = ([diff(x[e], x[n-1]) for e in range(n-1)]
         + [diff(y[n-1], y[e]) for e in range(n-1)])
    assert not annihilator([row for row in T if row != (0, 0)])
    # The df_e in zero-sum gauge span the differences df_e-df_{n-1}.
    # For such a difference (a,b), the wedge condition on omega says
    # that omega vanishes on (b,-a).
    rows = []
    for i in range(n-1):
        a, b = (s + t for s, t in zip(T[i], T[i+n-1]))
        if a or b:
            rows.append((b, -a))
    vertical_dim = len(annihilator(rows))
    # Every weakly order-preserving recession vector is a positive sum of
    # its upper-level indicators modulo constants. These are all the cuts.
    for z in product((0, 1), repeat=3):
        if len(set(z)) > 1 and all(z[i] >= z[j] for i, j in bounds):
            rows.append((z[1] - z[0], z[2] - z[0]))
    return T, vertical_dim, annihilator(rows)


def insert(row, pivots, limit=None):
    """Sparse exact elimination over Q using integer row operations.

    Stop at a column >= limit to leave the remaining variables uneliminated.
    """
    while row:
        i = min(row)
        if limit is not None and i >= limit:
            return row
        if i not in pivots:
            pivots[i] = row
            return {}
        p = pivots[i]
        g = gcd(p[i], row[i])
        a, b = p[i] // g, row[i] // g
        row = {j: t for j in row.keys() | p.keys()
               if (t := a*row.get(j, 0) - b*p.get(j, 0))}
    return {}


def wall_rank(walls, spaces):
    """Eliminate each wall's private covector before taking the global rank."""
    global_pivots = {}
    for incident in walls.values():
        assert len(incident) >= 2
        if not any(spaces[i][1] for i in incident):
            continue
        local_pivots = {}
        for i in incident:
            T, basis, offset = spaces[i]
            D = len(T)
            for k in (0, 1):
                # <ambient covector, T[:,k]> - omega_i[k] = 0.
                # Include incident facets on which omega_i is forced to zero.
                row = {j: t[k] for j, t in enumerate(T) if t[k]}
                row.update({D+offset+j: -v[k] for j, v in enumerate(basis) if v[k]})
                remainder = insert(row, local_pivots, D)
                insert(remainder, global_pivots)
    return len(global_pivots)


def merge(A, i):
    return A[:i] + (A[i] | A[i+1],) + A[i+2:]


def audit(n, r, nonbases):
    E = frozenset(range(n))
    w = [100**e for e in range(n)]
    bases = set(map(frozenset, combinations(E, r))) - {frozenset(map(int, s)) for s in nonbases}
    assert all(any(A - {i} | {j} in bases for j in B-A)
               for A in bases for B in bases for i in A-B)
    X, Y = flags(E, bases), flags(E, [E-B for B in bases])
    # Independent incidence totals from all one-block mergers of maximal
    # flags. At a wall with one extra minimum each minimizer can be dropped.
    refinements = defaultdict(int)
    for side, flags_one_side in (("x", X), ("y", Y)):
        for flag in flags_one_side:
            for i in range(len(flag)-1):
                refinements[side, merge(flag, i)] += 1
    walls, spaces = defaultdict(list), []
    vertical = ends = 0
    # Maximal flags and exactly n-3 minima characterize the open 2-cells.
    for A, B in product(X, Y):
        x = {e: i for i, S in enumerate(A) for e in S}
        y = {e: r+i for i, S in enumerate(B) for e in S}
        order = ([(i, i+1, 0, ('x', i)) for i in range(r-1)]
                 + [(i+1, i, 0, ('y', i-r)) for i in range(r, n-1)])
        for candidate in combinations(E, n-3):
            values = potentials(n, x, y, candidate, w)
            if values is None:
                continue
            I = frozenset(candidate)
            extra = [(x[e], y[e], -w[e], ('m', e)) for e in E-I]
            feasible = region(extra + order, *values)
            if feasible is None:
                continue
            bounds, labels = feasible
            for kind, i in labels:
                key = ((merge(A, i), B, I) if kind == 'x' else
                       (A, merge(B, i), I) if kind == 'y' else
                       (A, B, I | {i}))
                walls[key].append(len(spaces))
            T, dim, basis = local_forms(n, x, y, values[0], bounds)
            spaces.append((T, basis, ends))
            vertical += dim
            ends += len(basis)
    for (A, B, I), incident in walls.items():
        expected = (refinements["x", A] if len(A) < r else
                    refinements["y", B] if len(B) < n-r else len(I))
        assert len(set(incident)) == len(incident) == expected
    return len(spaces), len(walls), vertical, ends, ends-wall_rank(walls, spaces)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="skip the Vamos matroid")
    args = parser.parse_args()
    print("matroid facets walls vertical with_ends with_wall_lifts", flush=True)
    for name, n, r, nonbases, expected in CASES:
        if args.quick and name == "Vamos":
            continue
        result = audit(n, r, nonbases)
        print(name, *result, flush=True)
        if result != expected:
            raise RuntimeError(f"{name} expected {expected}, found {result}")
