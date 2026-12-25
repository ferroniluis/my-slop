"""Exact dimensions for Ferroni-Schroeter, Problem 6.5.

Python 3.10+, standard library. Commands for rank r and size n:
    python tutte_ranks.py field 4 7 --q 2
    python tutte_ranks.py graphic 6 15
    python tutte_ranks.py test

The field size q is assumed to be a prime power. The graphic routine uses
the partition matrix only in the dense range. The test compares with direct
enumeration of connected simple graphs up to six vertices.
"""
import argparse
from collections import Counter
from functools import cache
from math import comb, gcd
from itertools import combinations


def field(r, n, q=2):
    if r < 0 or q < 2:
        raise ValueError('Use r >= 0 and a prime power q >= 2.')
    points = [(q**i-1)//(q-1) for i in range(r+1)]
    if not r <= n <= points[r]:
        return 0
    return 1+sum(max(0, min(n-r, points[i]-i, points[r]-n-i)) for i in range(2,r))


def partitions(n, least=1):
    if n == 0:
        yield ()
    for j in range(least,n+1):
        for tail in partitions(n-j,j):
            yield (j,)+tail


@cache
def coarsen(lam):
    """Numbers of coarsenings by type. Distinguish blocks of equal size."""
    if not lam:
        return Counter({(): 1})
    result = Counter()
    groups = list(Counter(lam[1:]).items())

    def visit(i, unmerged, ways, total):
        if i == len(groups):
            for mu, c in coarsen(unmerged).items():
                result[tuple(sorted((total,)+mu))] += ways*c
            return
        size, count = groups[i]
        for h in range(count+1):
            visit(i+1, unmerged+(size,)*(count-h), ways*comb(count,h), total+h*size)
    visit(0, (), 1, lam[0])
    return result


def dim(rows):
    """Sparse elimination with integer row operations and gcd reduction."""
    basis = {}
    for row in rows:
        row = {j: a for j,a in row.items() if a}
        while row:
            j = min(row)
            if j not in basis:
                basis[j] = row
                break
            other = basis[j]
            a, b = row[j], other[j]
            d = gcd(a,b)
            a, b = a//d, b//d
            row = {k: x for k in row.keys() | other.keys()
                   if (x := b*row.get(k,0)-a*other.get(k,0))}
            if row:
                d = gcd(*row.values())
                if d > 1:
                    row = {k: x//d for k,x in row.items()}
    return len(basis)


def capacity(lam):
    return sum(comb(x,2) for x in lam)


def simple_sum(r,n):
    v = r+1
    m = comb(v,2)-n
    total = 1
    for i in range(2,r):
        t = r-i
        b,c = divmod(v,t+1)
        minimum = (t+1)*comb(b,2)+b*c
        total += min(comb(i+1,2), n-t)-max(0, minimum-m)-i
    return total


def matrix_rows(r,n):
    v = r+1
    N = comb(v,2)
    m = N-n
    parts = list(partitions(v))

    @cache
    def coeff(mu,k):
        a = capacity(mu)
        lo, hi = max(0,m-N+a+len(mu)-1), min(m,a)
        # Expand binom(z-lo,j) in binom(z,k) in the Newton interpolant.
        terms = Counter()
        for j in range(k,hi-lo+1):
            if lo == 0 and j != k:
                continue
            factor = 1 if j == k else (-1)**(j-k)*comb(lo+j-k-1,j-k)
            for x in range(j+1):
                terms[a-lo-x] += factor*(-1)**(j-x)*comb(j,x)
        return terms

    for k in range(1,m+1):
        ref = None
        for lam in parts:
            if not v-len(lam) <= k <= capacity(lam):
                continue
            if k >= r and lam in ((v,), (1,v-1)):
                continue
            row = Counter()
            for mu,c in coarsen(lam).items():
                for deg,b in coeff(mu,k).items():
                    row[v-len(mu),deg] += b*c
            if k < r and ref is None:
                ref = row
                continue
            if ref is not None:
                row.subtract(ref)
            yield row


def attains_bound(rows, bound):
    """A full-size minor mod a prime certifies the rational upper bound."""
    prime = 1000003
    basis = {}
    for vector in rows:
        row = {j: a%prime for j,a in vector.items() if a%prime}
        while row:
            j = min(row)
            if j not in basis:
                inv = pow(row[j], -1, prime)
                basis[j] = {k: (x*inv)%prime for k,x in row.items()}
                if len(basis) == bound:
                    return True
                break
            a = row[j]
            for k,x in basis[j].items():
                y = (row.get(k,0) - a*x)%prime
                if y:
                    row[k] = y
                else:
                    row.pop(k,None)
    return False


def graphic(r,n):
    if r < 0 or not r <= n <= comb(r+1,2):
        return 0
    if n == r:
        return 1
    if comb(r+1,2)-n >= 2*r-3:
        return simple_sum(r,n)
    if comb(r+1,2)-n >= r-1 and r >= 8:
        # The interval count is an upper bound in this range, even
        # when the closed-form equality theorem does not apply.
        upper = simple_sum(r,n)
        if attains_bound(matrix_rows(r,n), upper-1):
            return upper
    return 1+dim(matrix_rows(r,n))


def test():
    for r in range(1,6):
        edges = list(combinations(range(r+1),2))
        N = len(edges)
        ranks = []
        for mask in range(1 << N):
            labels = list(range(r+1))
            for j,(u,v) in enumerate(edges):
                if mask & (1 << j):
                    labels = [labels[u] if x == labels[v] else x for x in labels]
            ranks.append(r+1-len(set(labels)))
        # Deduplicate coordinate rows only after computing them directly.
        rows = [set() for _ in range(N+1)]
        for mask, rank in enumerate(ranks):
            if rank != r:
                continue
            a = [0]*((N+1)*(r+1))
            a[0] = 1
            subset = mask
            while subset:
                a[subset.bit_count()*(r+1)+ranks[subset]] += 1
                subset = (subset-1) & mask
            rows[mask.bit_count()].add(tuple(a))
        for n in range(r,N+1):
            direct = dim(dict(enumerate(row)) for row in rows[n])
            if graphic(r,n) != direct:
                raise ArithmeticError((r,n,direct,graphic(r,n)))
        print('All graph sizes passed for rank', r, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command',required=True)
    commands.add_parser('test')
    for kind in ('graphic','field'):
        sub = commands.add_parser(kind)
        sub.add_argument('r',type=int)
        sub.add_argument('n',type=int)
        if kind == 'field':
            sub.add_argument('--q',type=int,default=2)
    args = parser.parse_args()
    if args.command == 'test':
        test()
    elif args.command == 'field':
        print(field(args.r,args.n,args.q))
    else:
        print(graphic(args.r,args.n))
