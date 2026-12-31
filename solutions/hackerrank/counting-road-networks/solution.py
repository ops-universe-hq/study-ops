import sys
from decimal import Decimal,getcontext
getcontext().prec=10000000
getcontext().Emax=10000000
P=663224321
q=list(map(int,sys.stdin.buffer.read().split()))[1:]
n=max(q)
def mul(a,b,L):
    x=Decimal(''.join(str(i).zfill(24) for i in a))
    y=Decimal(''.join(str(i).zfill(24) for i in b))
    s=str(x*y).zfill(24*(len(a)+len(b)-1))
    return [int(s[i:i+24])%P for i in range(0,min(len(s),24*L),24)]
fac=[1]
g=[1]
p=w=1
for i in range(1,n+1):
    fac.append(fac[-1]*i%P)
    p=p*w%P
    w=w*2%P
    g.append(p)
v=pow(fac[n],P-2,P)
for i in range(n,0,-1):
    g[i]=g[i]*v%P
    v=v*i%P
inv=[1]
while len(inv)<n:
    m=len(inv)
    L=min(n,2*m)
    err=mul(g[:L],inv,L)[m:]
    inv.extend((-x)%P for x in mul(inv,err,L-m))
ans=mul(inv,[i*g[i]%P for i in range(1,n+1)],n)
print('\n'.join(str(ans[x-1]*fac[x-1]%P) for x in q))
