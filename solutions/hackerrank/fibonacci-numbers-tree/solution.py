import sys
read=sys.stdin.buffer.readline
P=1000000007
n,m=map(int,read().split())
p=[0,0]+[int(read()) for _ in range(n-1)]
kids=[[] for _ in p]
for i in range(2,n+1):
    kids[p[i]].append(i)
tin=[0]*len(p)
end=tin.copy()
dep=tin.copy()
stack=[1]
t=0
while stack:
    u=stack.pop()
    if u<0:
        end[-u]=t+1
    else:
        t+=1
        tin[u]=t
        dep[u]=dep[p[u]]+1
        stack.append(-u)
        stack.extend(kids[u])
up=[p]
for _ in range(n.bit_length()):
    h=up[-1]
    up.append([h[x] for x in h])
def lca(x,y):
    if tin[x]<=tin[y]<end[x]:return x
    if tin[y]<=tin[x]<end[y]:return y
    for h in reversed(up):
        z=h[x]
        if z and not tin[z]<=tin[y]<end[z]:
            x=z
    return p[x]
f=[0,1]
for _ in range(n+2):
    f.append((f[-1]+f[-2])%P)
def fib(k):
    a,b=0,1
    for bit in bin(k)[2:]:
        c=a*(2*b-a)%P
        d=(a*a+b*b)%P
        if bit=='1':
            a,b=d,c+d
        else:
            a,b=c,d
    return a,b
A=[0]*(n+1)
B=A.copy()
C=A.copy()
def add(i,a,b,c):
    while i<=n:
        A[i]+=a
        B[i]+=b
        C[i]+=c
        i+=i&-i
def total(x):
    a=b=c=0
    i=tin[x]
    while i:
        a+=A[i]
        b+=B[i]
        c+=C[i]
        i&=i-1
    return a*f[dep[x]+1]+b*f[dep[x]]-c
out=[]
for _ in range(m):
    op,x,y=read().split()
    x,y=int(x),int(y)
    if op==b'U':
        u,v=fib(y)
        d=dep[x]
        sign=1 if d%2==0 else -1
        a=sign*((u+v)*f[d-1]-v*f[d])%P
        b=sign*(v*f[d+1]-(u+v)*f[d])%P
        add(tin[x],a,b,v)
        add(end[x],-a,-b,-v)
    else:
        z=lca(x,y)
        out.append((total(x)+total(y)-total(z)-total(p[z]))%P)
print(*out,sep='\n')
