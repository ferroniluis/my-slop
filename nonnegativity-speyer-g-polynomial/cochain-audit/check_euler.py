"""Check the signed bounded-cell formula against equivariant K-localization.

Run python3 cochain-audit/check_euler.py with Python 3.10+ and no -O flag.
Only the standard library and the neighbouring gupta-audit module are needed.

For each labelled matroid with neither loops nor coloops on 2 to 6 elements,
and for U(3,7) and the Fano plane, compare the two polynomials
    sum_{bounded P} (-1)^dim(P) s^#coloops(in_P M)
    chi(X_E, lambda_{-1}(Q_M^vee) lambda_{s-1}(S_M)).
The first calculation uses difference constraints for the translated cones.
The second uses only fixed points on X_E, with no displacement or orbit
closure weight formula. Neither calculation uses a known value of g.
These are finite tests of the Euler identity, independent of the vanishing
argument. Coefficient tuples start at degree zero.
"""
from functools import lru_cache, reduce
from itertools import combinations
from math import prod
from operator import and_, xor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "gupta-audit"))
from check_gupta_minors import connected, localization_table, matroids


def cases(n):
    """Sets are bit masks. M[S] is the rank of S."""
    if n <= 6:
        E = (1 << n) - 1
        for M in matroids(n):
            if all(M[1 << i] and M[E ^ (1 << i)] == M[E] for i in range(n)):
                yield M
    else:
        # Nonzero vectors of F_2^3, labelled 1,...,7. Three distinct
        # vectors are dependent exactly when their binary xor is zero.
        fano = {sum(1 << (i-1) for i in triple)
                for triple in combinations(range(1, 8), 3)
                if reduce(xor, triple) == 0}
        for forbidden in (set(), fano):
            yield tuple(2 if s in forbidden else min(3, s.bit_count())
                        for s in range(1 << n))


def flags(subsets):
    """All flags, recorded by their proper nonempty prefix sets."""
    def extend(chain, prefix):
        yield chain
        for larger in subsets:
            if prefix < larger and prefix & larger == prefix:
                yield from extend(chain + (larger,), larger)
    yield from extend((), 0)


def blocks(n, flag):
    """Block numbers increase as the coordinate values decrease."""
    return tuple(sum(not (s >> i & 1) for s in flag) for i in range(n))


def pair_mask(block, ties):
    # For i < j, we have w_i < w_j. If u_i >= u_j in the second cone,
    # then x_i > x_j in the first, where u = x+w. Encode these pairs
    # once to reject incompatible cones before solving any constraints.
    return sum(1 << k for k, (i, j) in enumerate(combinations(range(len(block)), 2))
               if block[i] < block[j] or (ties and block[i] == block[j]))


def braid_cones(n):
    for flag in flags(range(1, (1 << n) - 1)):
        b = blocks(n, flag)
        order = sorted(range(n), key=b.__getitem__)
        edges = tuple((i, j, b[i] == b[j]) for i, j in zip(order, order[1:]))
        # Common proper prefixes correspond to common rays. Their presence
        # would give a nonzero recession direction, hence an unbounded cell.
        rays = sum(1 << s for s in flag)
        yield b, edges, rays, pair_mask(b, True), len(flag)


def dimension(block, edges, w):
    """Test simultaneous relative interiors and measure the dimension.

    The unknowns X_a are the values of x on its blocks. Store lower bounds
    D[a][b] on X_a-X_b. In the first flag consecutive values strictly
    decrease. In the second flag u_i=X_{block(i)}+w_i follows the prescribed
    order, with equality on ties.

    The translation before scaling is w_i=3**i, so distinct subsets have
    distinct sums. For integer shifts any feasible simple constraint cycle
    containing a strict inequality has integer slack at least one. Its length
    is at most n. Scaling the shifts by n+1 thus allows us to replace each
    strict inequality by a weak one with margin 1, without forcing a tie.
    """
    m = 1 + max(block)
    D = [[int(a < b) if a <= b else None for b in range(m)] for a in range(m)]
    for i, j, tied in edges:
        a, b = block[i], block[j]
        lower = w[j] - w[i] + int(not tied)
        if D[a][b] is None or D[a][b] < lower:
            D[a][b] = lower
        if tied and (D[b][a] is None or D[b][a] < -lower):
            D[b][a] = -lower
        if D[b][a] is not None and D[a][b] + D[b][a] > 0:
            return None

    # Longest paths. A positive cycle means infeasibility.
    for k in range(m):
        for a in range(m):
            if D[a][k] is None:
                continue
            for b in range(m):
                if D[k][b] is not None:
                    bound = D[a][k] + D[k][b]
                    if D[a][b] is None or D[a][b] < bound:
                        D[a][b] = bound
            if D[a][a] > 0:
                return None

    # The common-prefix test already excluded unbounded intersections.
    # A zero round-trip bound means a forced difference. Each class has
    # one free coordinate before quotienting by the common translation.
    assert all(v is not None for row in D for v in row)
    return sum(not any(D[a][b] + D[b][a] == 0 for b in range(a))
               for a in range(m)) - 1


def cell_table(n):
    """Cache the bounded intersections separately for each first cone."""
    cones = list(braid_cones(n))
    w = tuple((n + 1) * 3**i for i in range(n))

    @lru_cache(None)
    def cells(flag):
        block = blocks(n, flag)
        allowed = pair_mask(block, False)
        rays = sum(1 << s for s in flag)
        out = []
        for b, edges, other_rays, required, dim_tau in cones:
            if rays & other_rays or required & ~allowed:
                continue
            d = dimension(block, edges, w)
            if d is not None:
                assert d == len(flag) + dim_tau - (n-1)
                out.append((b, (-1)**d))
        return out
    return cells


def bounded_euler(M, cells):
    E = len(M)-1
    n, r = E.bit_count(), M[E]
    flats = [s for s in range(1, E) if all(
        s >> i & 1 or M[s | (1 << i)] > M[s] for i in range(n))]
    bases = [s for s in range(E+1) if s.bit_count() == M[s] == r]

    @lru_cache(None)
    def coloops(b):
        # Minus the block indices are a relative interior representative.
        weights = [sum(b[i] for i in range(n) if s >> i & 1) for s in bases]
        best = min(weights)
        return reduce(and_, (s for s, t in zip(bases, weights) if t == best)).bit_count()

    answer = [0] * (r+1)
    for flag in flags(flats):
        for b, sign in cells(flag):
            answer[coloops(b)] += sign
    return tuple(answer)


@lru_cache(None)
def elementary(indices, k):
    return sum(prod(part) for part in combinations(indices, k))


@lru_cache(None)
def numerator(n, basis, last):
    """Take the constant term at T_i=1+u*z_i, with z_i=i+1.

    Let B be the greedy basis and C its complement. The last element is
    in C because M has no coloops. Cancelling the fixed-point denominator
    against the two exterior-power products gives, up to the factor
    1/prod_j(z_{pi(j)}-z_{pi(j+1)}), the expression

      u^(1-r) prod_{i in C}(-z_i) prod_{i in B}(s+u*z_i)
              prod_{i in C except last}(1+u*z_i).

    In degree k in s this requires u^(r-k) from the B factors and u^(k-1)
    from the remaining factors. The whole fixed-point sum is regular at
    u=0, so its constant term is the ordinary Euler characteristic.
    """
    B = tuple(i+1 for i in range(n) if basis >> i & 1)
    C = tuple(i+1 for i in range(n) if not (basis >> i & 1))
    assert last+1 in C
    rest = tuple(i for i in C if i != last+1)
    factor = prod(-i for i in C)
    return tuple(factor * elementary(B, len(B)-k) * elementary(rest, k-1)
                 for k in range(1, len(B)+1))


def fixed_point_euler(M):
    n = (len(M)-1).bit_count()
    # The helper returns each permutation's prefix sequence and the
    # common denominator divided by the product of successive differences.
    common, table = localization_table(n)
    answer = [0] * (M[-1]+1)
    for steps, weight in table:
        basis = sum(1 << i for prefix, i in steps if M[prefix] > M[prefix ^ (1 << i)])
        for k, value in enumerate(numerator(n, basis, steps[-1][1]), 1):
            answer[k] += weight * value
    assert all(v % common == 0 for v in answer)
    return tuple(v // common for v in answer)


def main():
    total = disconnected = 0
    for n in range(2, 8):
        cells = cell_table(n)
        count = 0
        for M in cases(n):
            direct = bounded_euler(M, cells)
            localized = fixed_point_euler(M)
            assert direct == localized, (M, direct, localized)
            assert sum(direct) == 1
            count += 1
            disconnected += int(not connected(M))
            if n == 7:
                print("U(3,7)" if count == 1 else "Fano", direct)
        total += count
        print(f"n={n}: {count} comparisons passed", flush=True)
        cells.cache_clear()
    assert total == 1446 and disconnected == 213
    print(f"Passed {total} comparisons, including {disconnected} disconnected examples.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. Assertions are essential.")
    main()
