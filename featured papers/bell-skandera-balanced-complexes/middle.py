"""Verification for the intervals below the final Turan interval.
Run with Python 3.10+ without -O. No third-party packages are used.
The only floating-point operations suggest starting points for exact searches.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial
from sys import argv
from near import T, K

if not __debug__:
    raise RuntimeError("Run without -O")
@lru_cache(None)
def C(k):
    return F((k+1)*(k-1)**(k-1),k**k)

def trace(d,k,x):
    # Find w at most 1/100 above the point where d(mu-x)=1.
    u,v=x.numerator,x.denominator
    def ge(i):
        return ((100*k+i)*d*u)**k >= (d*u+v)**k*k**k*100**(k-1)*(100+i)
    i,j=0,100
    while not ge(j): j*=2
    while j-i>1:
        h=(i+j)//2
        if ge(h): j=h
        else: i=h
    return F(150*(k+1),(k-1)*(150+j))

def upper(d,k,s,x,refine=False):
    # x is a lower bound. If refine is true x is the left endpoint of
    # a closed subinterval of [s,s+1]. The upper bound works for
    # every larger degree and, if not refining, every larger part size.
    V=F(1,4)
    if refine:
        v=max(0,x-s-F(1,2)-F(1,d))
        V-=v*v
    H=min(F(k,5)/x+F(3,5), F(d,d-1)*V*(F(k,s)-F(k-1,2*(s+1))))
    J=F(1,2*s) if k==2 else 1+min(2,F(4,s))*(k-1)
    A,B=1+F(1,s),F(1,s)
    if refine:
        U=1+(1+F(k,4*s))/((d-1)*x)
        A=min(A,U**k)
        B=min(B,U**(k-1)/x)
    D=C(k)*A+F(k+1,d-1)*B*J
    D=min(D,F(46,125)*F(k+1,k-1)*(1+F(1,s))*(1+F(k-1,(d-1)*s))
          +F(4*(k+1),(d-1)*s)+(k+1)/x**k)
    return H+D

def large():
    # The discriminant comparison on 1/5 <= r <= 25/21
    for i in range(200,1191):
        a,b=F(i,1000),F(i+1,1000)
        g=F(7,10)*a*a/(1+2*a*a)
        Z=1+g+g*g/2
        assert (Z-1)/b-b/(5*Z)>F(609,10000)
    count=[0,0,0]
    for k in range(2,100):
        for s in range(1,8*k+1):
            x=F(s)
            E=upper(100,k,s,x)
            if E<=trace(100,k,x):
                count[0]+=1
                break
            if E<=F(81*k,125*(s+1)):
                count[1]+=1
                continue
            for i in range(max(48,40*s),40*(s+1)):
                x,y=F(i,40),F(i+1,40)
                E=upper(100,k,s,x,True)
                if E<=max(F(81*k,125)/y,trace(100,k,x)):
                    count[2]+=1
                else:
                    raise ArithmeticError((k,s,x,E))
        else: raise ArithmeticError(k)
    assert count==[98,1688,3264]
    print("large-degree table", *count,flush=True)

@lru_cache(None)
def height(d):
    # H_d >= H, verified directly by powering.
    M=factorial(d)**2
    for j in range(1,d+1): M*=j**j
    H=F(14,10) if d>=25 else F(11,10)
    if d<25:
        while ((d-1)/(H+F(1,100)))**(d*(d-1)//2)*d**(2*d)>=M: H+=F(1,100)
    assert ((d-1)/H)**(d*(d-1)//2)*d**(2*d)>=M
    return H

def gain(d,k,y):
    # Uniform lower bound on L/k whenever x<=y
    R=height(d)*(F(k,d)/y)**2
    return F(d,2*k)*R/(1+(1+F(2*d-1,6*(d-1)))*R)

def support(d,k,a,b):
    # Upper bound on max_u { a*u-b*K_{d,k}(u) }, b>0.
    ans=0
    gap=d-k
    for j in range(k,0,-1):
        D=gap+j
        n=max(j,a*j*D//(gap*b))
        def inc(h):
            v=h-h//D
            return a*T(D-1,j-1,v)-b*T(D-1,j,v)
        while n>j and inc(n-1)<0: n-=1
        while inc(n)>0: n+=1
        ans+=a*T(D,j,n)-b*T(D,j+1,n)
    return ans

S=2**24
def rootceil(a,b,k):
    y=int((a/b)**(1/k)*S)
    t=a*S**k
    while y**k*b<t:y+=1
    while (y-1)**k*b>=t:y-=1
    return F(y,S)

def layer(d,k,n):
    l,u=T(d,k,n),T(d,k,n+1)
    base=T(d,k+1,n)
    c,e=comb(d,k),comb(d,k+1)
    y=rootceil(u,c,k)
    z=gain(d,k,y)
    slope=y*F(e,c)/(1+z+z**2/2+z**3/6+z**4/24)
    def decide(a,b,z):
        return z+support(d-1,k-1,a,b)<b*(base+1)
    a,b=slope.numerator,slope.denominator
    if decide(a,b,a*l):return 0
    N=max(n+2,5 if d==3 else (7*d+3)//4)
    # P_k(j/(d*S)), P_{k+1}(j/(d*S)), using mean N/d
    B=(d*S)**k
    def P(j):
        return c*j**(k-1)*(k*N*S-(k-1)*j)
    def Q(j):
        return e*j**k*((k+1)*N*S-k*j)
    def ceiling(m):
        i,j=0,N*S
        while j-i>1:
            h=(i+j)//2
            if P(h)<m*B:i=h
            else:j=h
        return Q(j)
    L,U=ceiling(l),ceiling(u)
    if decide(U-L,(u-l)*B*d*S,L*(u-l)):return 1
    # Exact subdivision for the rare exceptions.
    def split(lo,hi):
        if ceiling(hi)<(1+K(d,k,lo))*B*d*S:return
        y=rootceil(hi,c,k)
        z=gain(d,k,y)
        if y*F(e*hi,c)<(K(d,k,lo)+1)*(1+z+z**2/2+z**3/6+z**4/24):return
        if lo==hi:raise ArithmeticError((d,k,n,lo))
        mid=(lo+hi)//2
        split(lo,mid)
        split(mid+1,hi)
    split(l,u-1)
    return 2

def finite(d):
    count=[0]*5
    for k in range(2,d):
        for s in range(1,8*k+1):
            E=upper(d,k,s,F(s))
            if E<=trace(d,k,F(s)):
                count[0]+=1
                break
            G=gain(d,k,F(s+1))
            if min(E,F(k,5*s)+F(23,5)+F(d,s**k))<=d*s*G/(1+G):
                count[1]+=1
                continue
            for n in range(d*s,d*(s+1)):
                count[2+layer(d,k,n)]+=1
        else:raise ArithmeticError((d,k))
        if T.cache_info().currsize>300000:T.cache_clear()
    T.cache_clear()
    K.cache_clear()
    return count
if __name__=="__main__":
    lo=int(argv[1]) if len(argv)>1 else 3
    hi=int(argv[2]) if len(argv)>2 else 99
    if lo==3:large()
    total=[0]*5
    for d in range(lo,hi+1):
        a=finite(d)
        print(d,*a,flush=True)
        total=[i+j for i,j in zip(total,a)]
    if (lo,hi)==(3,99):
        assert total==[4753,57847,487902,52196,38]
    print("total",*total)
