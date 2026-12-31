import sys
read=sys.stdin.buffer.readline
n,m,R=map(int,read().split())
g=[[] for i in range(n)]
for _ in range(n-1):
    a,b=map(int,read().split())
    a-=1
    b-=1
    g[a].append(b)
    g[b].append(a)
p=[-1]*(n+1)
d=[0]*(n+1)
lo=d.copy()
hi=d.copy()
st=[R-1]
time=0
while st:
    u=st.pop()
    if u<0:
        hi[~u]=time
        continue
    time+=1
    lo[u]=time
    d[u]=d[p[u]]+1
    st.append(~u)
    for v in g[u]:
        if v!=p[u]:
            p[v]=u
            st.append(v)
up=[p]
for _ in range(n.bit_length()):
    h=up[-1]
    up.append([h[i] for i in h])
def lca(u,v):
    if lo[u]<=lo[v]<=hi[u]:return u
    if lo[v]<=lo[u]<=hi[v]:return v
    for h in reversed(up):
        z=h[u]
        if z>=0 and not lo[z]<=lo[v]<=hi[z]:
            u=z
    return p[u]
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
    i=lo[x]
    while i:
        a+=A[i]
        b+=B[i]
        c+=C[i]
        i&=i-1
    k=d[x]
    return (a*k+b)*k+c
out=[]
for _ in range(m):
    op,*args=read().split()
    if op==b'U':
        x,v,k=map(int,args)
        x-=1
        h=d[x]-1
        b=2*v-k*(2*h+1)
        c=-(k*h+b)*h
        add(lo[x],k,b,c)
        add(hi[x]+1,-k,-b,-c)
    else:
        u,v=map(int,args)
        u-=1
        v-=1
        z=lca(u,v)
        out.append((total(u)+total(v)-total(z)-total(p[z]))//2%1000000007)
print(*out,sep='\n')
