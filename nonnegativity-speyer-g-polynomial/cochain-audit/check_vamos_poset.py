"""Small independent check of the D_k coloop filtration in rank 4.

No third-party packages.  Python 3.10+.
Powers of 3 as translation rule out any alternating cycle of ties.
Cells are pairs of strict upper flags, the first on x (flats), the
second on u=w+x (all subsets).  We include every unbounded cell.
"""
from functools import lru_cache
from itertools import combinations
from collections import Counter

def powers(mask):
    while mask:
        e=mask & -mask
        yield e
        mask ^= e

def check(name, nonbases, order):
    n=len(order)
    E=(1<<n)-1
    r=4
    bases={sum(B) for B in combinations(powers(E),r)}-set(nonbases)
    rk=[max((A&B).bit_count() for B in bases) for A in range(E+1)]
    assert all(rk[A|e|f]+rk[A]<=rk[A|e]+rk[A|f] for A in range(E+1) for e,f in combinations(powers(E^A),2))
    assert all(rk[A]+rk[E^A]>r for A in range(1,E))
    flats=[A for A in range(1,E) if all(rk[A|e]>rk[A] for e in powers(E^A))]
    # A strict difference is encoded by a margin of 1 after scaling w.
    # A simple cycle of inequalities has at most r edges. All offsets are
    # multiples of r+1. Thus the margin preserves feasibility exactly.
    w={1<<i:(r+1)*3**order[i] for i in range(n)}
    head=[max(powers(A),key=w.get,default=0) for A in range(E+1)]
    # For a weight flag, each e in the next block B is a coloop of
    # the greedy minor iff removing e lowers rank in the new prefix.
    coloops={(A,e):rk[A]-rk[A^e] for A in range(1,E+1) for e in powers(A)}
    cells={}
    total=Counter()
    def xflag(X,prev):
        for A in flats:
            if A>prev and (A&prev)==prev:
                xflag(X+(A,),A)
        blocks=[b^a for a,b in zip((0,)+X,X+(E,))]
        p=len(blocks)
        inf=1000*max(w.values())
        # s_ij = current lower bound on x_i - x_j, closed transitively
        s=[[j-i if j>=i else -inf for j in range(p)] for i in range(p)]
        def step(A,U,s,k):
            if k>=r:return
            if A==E:
                d=len(X)+len(U)+1-n
                assert 1<=k<=r-1 and 0<=d<k
                cells[(X,U)]=(k,d)
                total[k,d]+=1
                return
            H=[(i,head[B&~A]) for i,B in enumerate(blocks) if B&~A]
            # Head indices not forced to be below another head.
            possible=[(i,e) for i,e in H if all(s[j][i]<=w[e]-w[f] for j,f in H)]
            for q in range(1,len(possible)+1):
                for G in combinations(possible,q):
                    i,e=G[0]
                    chosen=sum(f for _,f in G)
                    ns=[row.copy() for row in s]
                    feasible=True
                    constr=[]
                    for j,f in H:
                        if i==j:continue
                        if chosen&f:
                            constr.append((j,i,w[e]-w[f]))
                            constr.append((i,j,w[f]-w[e]))
                        else:
                            constr.append((i,j,w[f]-w[e]+1))
                    for a,b,c in constr:
                        if ns[a][b]>=c:continue
                        if ns[b][a]+c>0:
                            feasible=False
                            break
                        # Every new improving path passes through a,b once.
                        for j in range(p):
                            if ns[j][a]<=-inf//2:continue
                            row=ns[j]
                            start=row[a]+c
                            for h,delta in enumerate(ns[b]):
                                if delta>-inf//2 and start+delta>row[h]:
                                    row[h]=start+delta
                    if feasible:
                        A2=A|chosen
                        k2=k+sum(coloops[A2,f] for _,f in G)
                        step(A2,U+((A2,) if A2<E else ()),ns,k2)
        step(0,(),s,0)
    xflag((),0)
    print(name,order,'cell counts by (number of coloops, dimension)',sorted(total.items()),flush=True)
    # Face inclusion is subflag inclusion in both coordinates.
    # The order complex has the same homotopy type as D_k (take the
    # two covers by principal lower ideals and by closed maximal
    # cells; intersections are contractible or empty with the same nerve).
    @lru_cache(None)
    def faces(C):
        X,U=C
        k,d=cells[C]
        found=set()
        if d:
            for i in range(len(X)+len(U)):
                j=i-len(X)
                B=(X[:i]+X[i+1:],U) if j<0 else (X,U[:j]+U[j+1:])
                if B in cells:
                    assert cells[B][0]<=k and cells[B][1]==d-1
                    found.add(B)
                    found.update(faces(B))
        return found
    dim=[]
    for t in (1,2,3):
        points={C:i for i,C in enumerate(C for C in cells if cells[C][0]<=t)}
        edges={(points[C],points[D]) for C in points for D in faces(C)}
        # A d=2 maximal face contributes one cone on its lower link.
        # Oriented triangles use (i,j)-(i,k)+(j,k), i>j>k in the face poset.
        tris=[(points[C],points[D],points[B]) for C in points for D in faces(C) for B in faces(D)]
        parent=list(range(len(points)))
        def find(i):
            while parent[i]!=i:
                parent[i]=parent[parent[i]]
                i=parent[i]
            return i
        for i,j in edges:parent[find(i)]=find(j)
        b0=len({find(i) for i in range(len(points))})
        # Exact boundary rank over Q via sparse integer elimination.
        pivots={}
        for i,j,k in tris:
            v={(i,j):1,(i,k):-1,(j,k):1}
            while v:
                lead=max(v)
                if lead not in pivots:
                    pivots[lead]=v
                    break
                pivot=pivots[lead]
                a,b=pivot[lead],v[lead]
                v={e:a*v.get(e,0)-b*pivot.get(e,0) for e in v.keys()|pivot.keys()}
                v={e:x for e,x in v.items() if x}
        b1=len(edges)-len(points)+b0-len(pivots)
        b2=len(tris)-len(pivots)
        red=(b0-1,b1,b2)
        assert all(red[j]==0 for j in range(3) if j!=t-1)
        dim.append(red[t-1])
        print('D',t,'simplices',len(points),len(edges),len(tris),'reduced Betti',red,flush=True)
    print('Q =', [1]+dim)
    print('g predicted from reduced homology =', [1+dim[0],dim[0]+dim[1],dim[1]+dim[2],dim[2]],flush=True)
    return dim

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O. Assertions are essential.')
    # Nonbases AB, AC, AD, BC, BD for A=12,B=34,C=56,D=78.
    for order in [tuple(range(8)),(4,7,5,0,2,3,6,1)]:
        assert check('Vamos',(15,51,195,60,204),order)==[14,11,1]
