"""Audit the activity and first-pair formulas in section 7.1, by enumeration.

Use exchange tests to compute activities. Independently generate admissible
Delannoy paths starting at (1,1) and inspect the first D or NE occurrence.
No auxiliary packages. Python 3.10+ without optimization.
"""
from collections import Counter
from itertools import combinations
from math import comb


def activities(B, bases, n):
    inside, outside = set(B), set(range(1, n+1)) - set(B)

    def can_swap(i, j):
        return tuple(sorted(inside - {i} | {j})) in bases

    internal = sum(not any(can_swap(i, j) for j in outside if j < i) for i in inside)
    external = sum(not any(can_swap(i, j) for i in inside if i < j) for j in outside)
    return internal, external


def paths(n, U, x=1, y=1, word=''):
    r = len(U)
    if (x, y) == (n-r, r):
        yield word
        return
    if x < n-r:
        yield from paths(n, U, x+1, y, word+'E')
    # The next vertical step must be strictly to the right of the upper
    # path's corresponding step, including when a diagonal expands to NE.
    if y < r and x > U[y]-y-1:
        yield from paths(n, U, x, y+1, word+'N')
        if x < n-r:
            yield from paths(n, U, x+1, y+1, word+'D')


def check(n, U, bases):
    A = set()
    for B in bases:
        ia, ea = activities(B, bases, n)
        assert ia == sum(b == u for b, u in zip(B, U)) and ea == B[0]-1
        if (ia, ea) == (0, 1):
            A.add(B)
    g, q = Counter(), Counter()
    for B in A:
        a = sum(i < n and i+1 not in B and tuple(sorted(set(B)-{i}|{i+1})) in A
                for i in B)
        for k in range(a+1):
            g[k+1] += comb(a, k)
        for k in range(a):
            q[k+1] += comb(a-1, k)
    P, Q = Counter(), Counter()
    for word in paths(n, U):
        k = word.count('D')+1
        P[k] += 1
        if 'NE' in word and ('D' not in word or word.index('NE') < word.index('D')):
            Q[k] += 1
    assert g == P and q == Q, (n, U, g, P, q, Q)
    q[0] = 1
    assert all(g[k] == q[k-1]+q[k] for k in range(1, n+1))
    return sum(P.values())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O. Assertions are essential.')
    count = total = basis_count = 0
    for n in range(2, 12):
        for r in range(1, n):
            subsets = list(combinations(range(1, n+1), r))
            for U in subsets:
                if U[0] != 1 or U[-1] == n:
                    continue
                bases = {B for B in subsets if all(b >= u for b, u in zip(B, U))}
                total += check(n, U, bases)
                count += 1
                basis_count += len(bases)
    print(count, 'presentations,', basis_count, 'basis tests,', total, 'admissible paths')
