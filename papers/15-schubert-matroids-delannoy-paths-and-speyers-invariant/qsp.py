"""Recognition of quasi series-parallel matroid subdivisions. Python >= 3.9.

Run python qsp.py for exact examples. Run python qsp.py data.json to solve
a matroid given by {"n": 5, "bases": [[0,1], ...]} on range(n). Include
"heights" (integers in the same order as the bases) to try only the split
choices suggested by those heights. Checking these choices does not in
itself check that the given heights realize the subdivision.
The solver constructs heights directly in rank or corank <= 3. Otherwise
it uses up to 3**(number of octahedra) trials per connected component. A certificate can instead be passed to reconstruct().
All sets used in the Python interface are frozensets of integers.
"""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
import json
import sys


def subsets(E, k):
    return map(frozenset, combinations(sorted(E), k))


def validate(E, bases):
    if (not bases or len({len(B) for B in bases}) != 1
            or not all(B <= E for B in bases)):
        raise ValueError("Invalid ground set or basis sizes")
    for B in bases:
        for C in bases:
            for i in B - C:
                if not any((B - {i}) | {j} in bases for j in C - B):
                    raise ValueError(f"Basis exchange fails at {B}, {C}, {i}")


def components(E, bases):
    B = next(iter(bases))
    remaining = set(E)
    while remaining:
        todo, part = [remaining.pop()], set()
        while todo:
            i = todo.pop()
            part.add(i)
            adj = {j for j in remaining if B ^ {i, j} in bases}
            remaining -= adj
            todo.extend(adj)
        yield frozenset(part)


def fibers(bases):
    """I consists of the doubles, S consists of the singles."""
    return sorted({(A & B, A ^ B) for A, B in
                   combinations_with_replacement(bases, 2)},
                  key=lambda p: (len(p[1]), sorted(p[0]), sorted(p[1])))


def four(S):
    """The three matchings on a four-set. Each excludes its own two pairs."""
    i = min(S)
    for j in sorted(S - {i}):
        p = frozenset([i, j])
        yield frozenset([p, S - p])


def corners(I, matching):
    return frozenset(I | frozenset(t) for t in product(*matching))


def octahedra(bases, keys):
    return [(I, S) for I, S in keys if len(S) == 4
            and all(I | p in bases for p in subsets(S, 2))]


def infer(bases, keys, choices):
    """Return all forced matched cubes, or None if the square test fails."""
    match, cubes = {}, {}
    for I, S in keys:
        k = len(S) // 2
        if k == 0:
            candidates = [frozenset()]
        elif k == 1:
            candidates = [frozenset([S])]
        elif k == 2:
            candidates = [m for m in four(S) if corners(I, m) <= bases]
            if len(candidates) == 3:
                q = choices[I, S]
                if q not in candidates:
                    raise ValueError("Invalid split")
                candidates = [q]
        else:
            i = min(S)
            candidates = []
            for j in sorted(S - {i}):
                p = frozenset([i, j])
                tail = match.get((I | {i}, S - p))
                if tail is None:
                    continue
                m = tail | {p}
                if all(match.get((I | {x}, S - e)) == m - {e}
                       for e in m for x in e):
                    candidates.append(m)
        if len(candidates) != 1:
            return None
        m = candidates[0]
        if 2**k > len(bases):
            return None
        match[I, S] = m
        cubes[I, S] = corners(I, m)
        if not cubes[I, S] <= bases:
            return None
    return cubes


def close(family, added, cubes):
    """Incrementally close an already closed family plus a new basis."""
    seen, todo = set(family), {added} - family
    while todo:
        A = todo.pop()
        for B in seen:
            C = cubes[A & B, A ^ B]
            if A not in C or B not in C:
                return None
            todo.update(C - seen - {A})
        seen.add(A)
    return frozenset(seen)


def activities(E, bases):
    order = sorted(E)
    for B in bases:
        if order[0] not in B:
            continue
        parents = [[B ^ {i, j} for i in order[:t] if B ^ {i, j} in bases]
                   for t, j in enumerate(order) if t]
        if all(parents):
            yield B, parents


def reconstruct(E, bases, choices, keys=None):
    """For a connected matroid with >= 2 elements, return maximal cells
    (each a frozenset of bases) or None. choices[(I,S)] is a matching,
    e.g. frozenset([frozenset([0,1]), frozenset([2,3])])."""
    if keys is None:
        keys = fibers(bases)
    cubes = infer(bases, keys, choices)
    if cubes is None:
        return None
    cells = set()
    for B, parents in activities(E, bases):
        F = frozenset([B])
        for options in parents:
            for neighbor in options:
                bigger = close(F, neighbor, cubes)
                if bigger is not None:
                    F = bigger
                    break
            else:
                return None
        if F in cells:
            raise AssertionError("Two activity bases gave the same cell")
        cells.add(F)
    return frozenset(cells)


def solutions(E, bases, heights=None):
    """Generate all solutions for a connected component, or try one choice."""
    if len(E) < 2:
        yield {}, frozenset([bases])
        return
    keys = fibers(bases)
    octs = octahedra(bases, keys)
    options = []
    for I, S in octs:
        opts = list(four(S))
        if heights is not None:
            costs = [sum(heights[I | p] for p in m) for m in opts]
            a, b, c = sorted(costs)
            if a != b or b >= c:
                return
            opts = [opts[costs.index(c)]]
        options.append(opts)
    for values in product(*options):
        choices = dict(zip(octs, values))
        cells = reconstruct(E, bases, choices, keys)
        if cells is not None:
            yield choices, cells


def low_rank_heights(E, bases):
    """Connected, loopless, rank <= 3. None means a line inequality fails.
    Use the dual transversal presentation of the simplification.
    Lexicographic optimization gives integer heights without a numerical LP.
    """
    r = len(next(iter(bases)))
    together = {p for B in bases for p in subsets(B, 2)}
    rep = {i: min(j for j in E if frozenset([i, j]) not in together) for i in E}
    points = frozenset(rep.values())
    simple = {frozenset(rep[i] for i in B) for B in bases}
    slots = []
    if r == 3:
        lines = {frozenset(i for i in points if p | {i} not in simple)
                 for p in subsets(points, 2)}
        for L in sorted(lines, key=sorted):
            slots.extend([L] * (len(L) - 2))
    t = len(points) - r
    if len(slots) > t:
        return None
    slots.extend([points] * (t - len(slots)))
    slot_indices = frozenset(range(t))

    def feasible(rows, cols):
        owner = {}
        def augment(i, seen):
            for x in slots[i] & cols:
                if x in seen:
                    continue
                seen.add(x)
                if x not in owner or augment(owner[x], seen):
                    owner[x] = i
                    return True
            return False
        return all(augment(i, set()) for i in rows)

    height = {}
    point_index = {x:i for i,x in enumerate(sorted(points))}
    for B in simple:
        cols = points - B
        if not feasible(slot_indices, cols):
            return None
        h = 0
        for i in range(t):
            rows = range(i+1, t)
            for x in sorted(slots[i] & cols):
                if feasible(rows, cols - {x}):
                    h -= 1 << ((t-1-i)*len(points) + len(points)-1-point_index[x])
                    cols = cols - {x}
                    break
            else:
                raise AssertionError("A feasible assignment lost its completion")
        height[B] = h
    return {B:height[frozenset(rep[i] for i in B)] for B in bases}


def solve(E, bases, heights=None):
    """Find a solution componentwise. The product is returned as maximal cells."""
    validate(E, bases)
    ref = next(iter(bases))
    total = [frozenset([frozenset()])]
    for part in components(E, bases):
        proj = frozenset(B & part for B in bases)
        h = None if heights is None else {A: heights[A | (ref-part)] for A in proj}
        r = len(next(iter(proj)))
        if h is None and len(part)>1 and min(r, len(part)-r) <= 3:
            if r <= 3:
                h = low_rank_heights(part, proj)
            else:
                dh = low_rank_heights(part, frozenset(part-B for B in proj))
                h = None if dh is None else {B:dh[part-B] for B in proj}
            if h is None:
                return None
        result = next(solutions(part, proj, h), None)
        if result is None:
            return None
        total = [frozenset(A | B for A in C for B in D)
                 for C in total for D in result[1]]
    return frozenset(total)


def beta(E, bases):
    """Independent check using the alternating rank sum."""
    r = len(next(iter(bases)))
    return sum((-1)**(r+k)*max(len(X & B) for B in bases)
               for k in range(len(E)+1) for X in subsets(E, k))


def demo():
    E = frozenset(range(5))
    U = frozenset(subsets(E, 2))
    ans = list(solutions(E, U))
    assert len(ans) == 15 and all(len(C) == 3 for q, C in ans)
    assert solve(E,U) in [C for _,C in ans]
    print("U(2,5): 15 of 243 assignments accepted, each with 3 cells.")
    E = frozenset(range(6))
    edges = list(combinations(range(4), 2))
    K = frozenset(B for B in subsets(E, 3)
                  if len({v for i in B for v in edges[i]}) == 4)
    assert next(solutions(E,K), None) is None and solve(E, K) is None
    print("M(K4): rejected.")
    E = frozenset(range(7))
    P = frozenset(subsets(E, 3)) - {frozenset(t) for t in
        [(0,1,4), (0,2,5), (0,3,6), (1,2,3), (4,5,6)]}
    validate(E, P)
    assert solve(E,P) is None and solve(E,frozenset(E-B for B in P)) is None
    # P7 has many octahedra. A necessary local test suffices to reject it.
    # In P7/1 there are four parallel classes {0,4},{2,3},{5},{6}.
    # For each of three six-point restrictions check all matchings.
    def matchings(S):
        if not S:
            yield frozenset()
        else:
            a = min(S)
            for b in S-{a}:
                for m in matchings(S-{a,b}):
                    yield m | {frozenset([a,b])}
    rep = [0,1,2,2,0,5,6]
    possible = set(four(frozenset([0,2,5,6])))
    for removed in (2,3,4):
        compat = set()
        for m in matchings(E-{removed}):
            C = corners(frozenset(), m)
            if C <= P:
                pairs = {frozenset(rep[x] for x in B-{1}) for B in C if 1 in B}
                compat |= {split for split in possible if not split <= pairs}
        possible &= compat
    assert not possible
    print("P7: no compatible split on the simplified contraction by 1.")
    for n in range(8, 13):
        E = frozenset(range(n))
        forbidden = {frozenset([i,(i+1)%n,(i+3)%n]) for i in E-{0,4}}
        cyc = frozenset(subsets(E,3)) - forbidden
        assert solve(E, cyc) is None
        for p in E:
            deletion = frozenset(B for B in cyc if p not in B)
            assert low_rank_heights(E-{p},deletion) is not None
            if n==8:
                assert solve(E-{p},deletion) is not None
    print("Cyclic examples n=8,...,12: rejected, all one-point deletions pass the line test.")
    E = frozenset(range(8))
    legs = [frozenset([i,i+1]) for i in (0,2,4,6)]
    H = legs[2] | legs[3]
    V = (frozenset(subsets(E, 4)) - {A|B for A,B in combinations(legs,2)}) | {H}
    def vforms(B):
        y = [len(B & p)-1 for p in legs]
        for k in range(1,4):
            for I in combinations(range(4), k):
                yield sum(y[i] for i in I)
        yield 2*len(B & H)-5
    limits = [({0,2,3,4,5},3), ({1,2,3,6},3), ({0,6,7},2), ({1,4,5,7},3)]
    N = frozenset(B for B in subsets(E, 4) if all(len(B & F)<=r for F,r in limits))
    A, D = frozenset(range(4)), frozenset(range(4,8))
    assert A in N and D in N
    for i in (0,1):
        assert {j for j in D if A^{i,j} in N and D^{i,j} in N} == {7}
    rows = [(-2,-2,-3,-2,-2,7), (-2,-2,-2,-2,-2,6),
            (-2,-1,-3,-2,-1,6), (-2,-1,-1,-2,-1,4),
            (-2,0,-3,-1,0,4), (-2,0,0,-2,-1,2),
            (-1,0,-2,-1,0,3), (-1,0,0,-1,0,1),
            (0,0,-1,0,0,1), (0,0,0,0,0,0)]
    def nforms(B):
        for a,b,c,d,e,k in rows:
            yield k+sum((a,b,c,c,d,e,0,0)[i] for i in B)
    for name, bases, forms, count in [("Vamos",V,vforms,15), ("non-BO",N,nforms,10)]:
        vals = {B:tuple(forms(B)) for B in bases}
        h = {B:max(vals[B]) for B in bases}
        cells = solve(E, bases, h)
        direct = frozenset(frozenset(B for B in bases if vals[B][i]==h[B])
                           for i in range(count))
        assert cells == direct and len(cells) == count == beta(E,bases)
        for C in cells:
            validate(E, C)
            assert beta(E,C) == 1
        print(f"{name}: {len(bases)} bases, {len(octahedra(bases,fibers(bases)))} "
              f"octahedra, {len(cells)} cells. Basis counts: {dict(sorted(Counter(map(len,cells)).items()))}")


if __name__ == '__main__':
    if len(sys.argv) == 1:
        demo()
    else:
        with open(sys.argv[1]) as f:
            data = json.load(f)
        E = frozenset(range(data["n"]))
        seq = list(map(frozenset, data["bases"]))
        if "heights" in data and len(data["heights"]) != len(seq):
            raise ValueError("One height per basis is required")
        h = None if "heights" not in data else dict(zip(seq, data["heights"]))
        cells = solve(E, frozenset(seq), h)
        if cells is None:
            print("No subdivision." if h is None else "The proposed split choices failed.")
        else:
            print(json.dumps(sorted(sorted(sorted(B) for B in C) for C in cells)))
