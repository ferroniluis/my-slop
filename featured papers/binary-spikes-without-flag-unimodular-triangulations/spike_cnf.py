"""Necessary level-two and level-three carrier clauses on four ordered spike legs.

All input data are computed directly from the binary representation. Equalities
between the four ordered three-leg faces are imposed on their edge variables.
Output is standard DIMACS in a deterministic order.
"""
import argparse
from itertools import combinations, combinations_with_replacement
from collections import defaultdict

def binary_bases(r):
    vectors = [v for i in range(r) for v in (1<<i, ((1<<r)-1) ^ (1<<i))]
    bases = []
    for B in combinations(range(2*r), r):
        span = {0}
        for i in B:
            span |= {x ^ vectors[i] for x in span}
        if len(span) == 1<<r:
            bases.append(sum(1<<i for i in B))
    return bases

def incidence(mask):
    # Hexadecimal digits store the eight coordinates separately through degree 3.
    return sum(1 << (4*i) for i in range(8) if mask >> i & 1)

def four_leg_cnf():
    bases = binary_bases(4)
    C = binary_bases(3)
    assert len(bases)==56 and len(C)==16
    ids = {b:i for i,b in enumerate(bases)}
    pairs = list(combinations(range(56),2))
    parent = {p:p for p in pairs}
    def find(p):
        while p!=parent[p]:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p
    def unite(p,q):
        p,q = sorted((find(p),find(q)))
        parent[q] = p
    embeddings = []
    for legs in combinations(range(4),3):
        missing, = set(range(4))-set(legs)
        image = []
        for U in C:
            V = 1<<(2*missing)
            for j,i in enumerate(legs):
                V |= ((U>>(2*j))&3)<<(2*i)
            image.append(ids[V])
        embeddings.append(image)
    for i,j in combinations(range(16),2):
        copies=[tuple(sorted((image[i],image[j]))) for image in embeddings]
        for p in copies[1:]: unite(copies[0],p)
    degrees = list(map(incidence,bases))
    fibers = defaultdict(list)
    for p in pairs:
        fibers[degrees[p[0]]+degrees[p[1]]].append(p)
    roots = sorted({find(p) for p in pairs})
    edge = {p:i+1 for i,p in enumerate(roots)}
    number = len(edge)
    clauses = set()
    def add(row):
        clauses.add(tuple(sorted(set(row))))
    forced = {find(g[0]) for g in fibers.values() if len(g)==1}
    # Zero denotes an edge forced by a singleton quadratic fiber. A repeated
    # vertex of a monomial adds no edge test.
    idx={p:(0 if find(p) in forced else edge[find(p)]) for p in pairs}
    def exactly_one(vs):
        if vs.count(0)>1: add(()); return
        if 0 in vs:
            for v in vs:
                if v: add((-v,))
            return
        add(vs)
        for v,w in combinations(vs,2): add((-v,-w))
    for g in fibers.values(): exactly_one([idx[p] for p in g])
    fibers.clear()
    for t in combinations_with_replacement(range(56),3):
        u=sum(degrees[i] for i in t)
        # Only codimension-at-least-two coordinate faces are needed.
        if sum(((u >> (4*i)) & 15) in (1,2) for i in range(8)) > 6:
            continue
        opts=tuple(sorted({idx[i,j] for i,j in combinations(t,2)
                           if i!=j and idx[i,j]}))
        fibers[u].append(opts)
    aux={}
    for g in fibers.values():
        if len(g)==1 and not g[0]: continue
        vs=[]
        for t in g:
            if len(t)<=1:
                vs.append(t[0] if t else 0)
            else:
                if t not in aux:
                    number+=1
                    aux[t]=number
                    for v in t:add((-number,v))
                    add((number,*(-v for v in t)))
                vs.append(aux[t])
        exactly_one(vs)
    # Central midpoint options on the first two and the first three legs.
    # These are used only to divide the verification into exhaustive cases.
    def central_options(k):
        outside = sum(1 << (2*i) for i in range(k,4))
        face = [i for i,b in enumerate(bases) if b >> (2*k) == outside >> (2*k)]
        inside_mask = (1 << (2*k))-1
        return tuple(sorted(idx[i,j] for i,j in combinations(face,2)
                            if (bases[i] ^ bases[j]) == inside_mask))
    quadrilateral = central_options(2)
    three_leg = central_options(3)
    assert len(quadrilateral) == 2 and len(three_leg) == 6
    assert quadrilateral in clauses and three_leg in clauses
    return number, sorted(clauses,key=lambda c:(len(c),c)), (quadrilateral, three_leg)
def write(path):
    n,clauses,_=four_leg_cnf()
    with open(path,'w') as out:
        print('p cnf',n,len(clauses),file=out)
        for c in clauses: print(*c,0,file=out)
    print(n,'variables,',len(clauses),'clauses')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('dimacs')
    write(ap.parse_args().dimacs)
