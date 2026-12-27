# Boundary walks on H=4. Empty middle column is a vertical winding cycle.
from itertools import product, combinations
steps=[(0,1),(1,0),(0,-1),(-1,0)]
turns=[[2,3,0,1],[1,0,3,2],[3,2,1,0]]
def trace(a,row):
    x,y,i=0,row,3; path=[]
    while 0<=x<3:
        path.append((x,y))
        j=turns[a[x,y]][i]
        dx,dy=steps[j];x+=dx;y=(y+dy)%4;i=j^2
    return x,y,path
for directed in (False,True):
    def states(x,y):
        return (0,1+(x+y)%2) if directed else (0,1,2)
    cnt=0
    sites=list(product([0,2],range(4)))
    for choices in product(*(states(*s) for s in sites)):
        a=dict(zip(sites,choices));a.update({(1,y):0 for y in range(4)})
        P={y:trace(a,y) for y in range(4)}
        before={y for y in P if P[y][0]==3}
        for u,v in combinations(sorted(before),2):
            if directed and (u-v)%2==0:continue
            i,j=[next(s for s in P[y][2] if s[0]==1) for y in (u,v)]
            assert i!=j
            for b,c in product(states(*i)[1:],states(*j)[1:]):
                A=a.copy();A[i]=b;A[j]=c
                x,y,Q=trace(A,u)
                if (x,y)==(-1,v):
                    assert max(x for x,y in Q)==1
                    assert before-{u,v}=={y for y in P if trace(A,y)[0]==3}
                    cnt+=1;break
            else:raise AssertionError('switch failed')
    assert cnt>0
    print('Manhattan' if directed else 'Lorentz',cnt)
# Enumerate lower box pairings on a width 3 by height 2 rectangle
from collections import Counter
from fractions import Fraction
for direct in (0,1):
    def match(upper):
        D=Counter();sites=list(product(range(3),range(2)))
        for vals in product(*[(0,1+(x+y)%2) if direct else (0,1,2) for x,y in sites]):
            A=dict(zip(sites,vals));pairs=[]
            for k in range(3):
                x=k;y=upper;i=0 if upper else 2
                while 0<=x<3 and 0<=y<2:
                    j=turns[A[x,y]][i];dx,dy=steps[j];x+=dx;y+=dy;i=j^2
                if y==2-3*upper:pairs.append((k,x))
            D[tuple(pairs)]+=1
        return D
    D=match(0);assert D==match(1)
    z=sum(D.values())
    hit=Fraction(sum(D[a]*D[b] for a in D for b in D if set(a)&set(b)),z*z)
    bound=Fraction(z-D[()],z)**2/9
    print(direct,hit,bound);assert hit>=bound>0
