from fractions import Fraction as F
from itertools import combinations
from math import comb

RS=(20,150)
def score(v,r):
    a,c,h,p=v
    attacks=(1200+36*h)//100
    return F(attacks*(100+4*a)*(100+min(100,10+4*c)),12*(100+max(0,r-5*p)))

def brute(b):
    for i,j,k in combinations(range(b+3),3):
        yield (i,j-i-1,k-j-1,b+2-k)

def reduced(b):
    # Once p=30, both targets have zero effective armor; additional p is dominated by a.
    for p in range(min(b,30)+1):
        prev=-1
        for h in range(b-p+1):
            n=(1200+36*h)//100
            if n==prev: continue
            prev=n
            s=b-p-h
            # Exact vertex of the unsaturated quadratic: (4*s-10)/8.
            q=(4*s-10)//8
            cap=min(s,22)
            cs={max(0,min(cap,x)) for x in (q,q+1)}
            if s>=23: cs.add(23)
            for c in sorted(cs): yield (s-c,c,h,p)

def solve(vs):
    rows=[(v,*(score(v,r) for r in RS)) for v in vs]
    m=tuple(max(row[i] for row in rows) for i in (1,2))
    opt=tuple(sorted(row[0] for row in rows if row[i]==m[i-1]) for i in (1,2))
    def robust(row):return min(row[1]/m[0],row[2]/m[1])
    rb=max(map(robust,rows))
    rt=sorted(row[0] for row in rows if robust(row)==rb)
    return (len(rows),m,opt,rb,rt)

for b in range(41):
    full=solve(brute(b));fast=solve(reduced(b))
    assert full[0]==comb(b+3,3)
    assert full[1:]==fast[1:],(b,full,fast)
print('Budget 0..40: exact values and ALL ties for both objectives and robust objective: 41/41 PASS')
for b in (40,500):
    z=solve(reduced(b))
    print('B=',b,'full_count=',comb(b+3,3),'reduced_count=',z[0],'max=',tuple(map(str,z[1])),'argmax=',z[2],'robust=',str(z[3]),'robust_argmax=',z[4])
for r,expected in zip(RS,(((19,17,0,4),F(7832,25)),((21,19,0,0),F(17112,125)))):
    v=(0,0,0,0)
    for _ in range(40):
        candidates=[tuple(x+(j==k) for k,x in enumerate(v)) for j in range(4)]
        v=max(candidates,key=lambda w:score(w,r))
    assert (v,score(v,r))==expected
print('Greedy tie-order reference: 2/2 PASS')
