import sys
from bisect import bisect_right
from array import array
def numbers():
    for line in sys.stdin.buffer:
        yield from map(int,line.split())
it=numbers()
n=next(it)
adj=[-1]*(n+1)
to=[]
nxt=[]
weights=[]
for _ in range(n-1):
    u,v,w=next(it),next(it),next(it)
    for a,b in ((u,v),(v,u)):
        nxt.append(adj[a])
        adj[a]=len(to)
        to.append(b)
        weights.append(w)
lo=[0]*(n+1)
hi=lo.copy()
cost=lo.copy()
order=[]
st=[1]
while st:
    u=st.pop()
    if u<0:
        hi[-u]=len(order)
        continue
    lo[u]=len(order)
    order.append(u)
    st.append(-u)
    j=adj[u]
    while j>=0:
        v=to[j]
        if not hi[v]:
            cost[v]=weights[j]
            st.append(v)
        j=nxt[j]
    hi[u]=-1
del adj,nxt,to,weights,st
children=[]
begin=[0]*(n+1)
end=begin.copy()
for u in order:
    begin[u]=len(children)
    t=lo[u]+1
    while t<hi[u]:
        children.append(t)
        t=hi[order[t]]
    end[u]=len(children)
ev=[-1]*(n+1)
nxt=array('i')
left=array('i')
right=array('i')
val=array('q')
def event(x,l,r,w):
    if x>=n or not w:return
    nxt.append(ev[x])
    ev[x]=len(left)
    left.append(l)
    right.append(r)
    val.append(w)
bonus=[0]*(n+1)
for _ in range(next(it)):
    u,v,w=next(it),next(it),next(it)
    if u==v:
        bonus[u]+=w
        continue
    if lo[u]>lo[v]:u,v=v,u
    a,b=lo[v],hi[v]
    if hi[u]<=a:
        event(a,lo[u],hi[u],w)
        event(b,lo[u],hi[u],-w)
    else:
        j=children[bisect_right(children,a,begin[u],end[u])-1]
        event(a,0,j,w)
        event(b,0,j,-w)
        event(hi[order[j]],a,b,w)
dist=[0]*(n+1)
for u in order:
    for j in range(begin[u],end[u]):
        t=children[j]
        v=order[t]
        dist[v]=dist[u]+cost[v]-bonus[v]
        event(hi[v],t,hi[v],bonus[v]+bonus[u]-2*cost[v])
del cost,children,begin,end,lo,hi
N=1<<(n-1).bit_length()
T=[-10**17]*(2*N)
L=[0]*(2*N)
def solve():
    ans=0
    for x,u in enumerate(order):
        j=ev[x]
        while j>=0:
            a=left[j]+N
            b=right[j]+N
            w=val[j]
            j=nxt[j]
            i=a
            r=b-1
            while i<=r:
                if i&1:
                    T[i]+=w
                    L[i]+=w
                    i+=1
                if not r&1:
                    T[r]+=w
                    L[r]+=w
                    r-=1
                i>>=1
                r>>=1
            i=a>>1
            r=(b-1)>>1
            while i!=r:
                k=i+i
                T[i]=L[i]+max(T[k],T[k+1])
                k=r+r
                T[r]=L[r]+max(T[k],T[k+1])
                i>>=1
                r>>=1
            while i:
                k=i+i
                T[i]=L[i]+max(T[k],T[k+1])
                i>>=1
        i=x+N
        T[i]=dist[u]+bonus[u]
        i>>=1
        while i:
            k=i+i
            T[i]=max(T[k],T[k+1])
            i>>=1
        ans=max(ans,T[1]-dist[u])
    print(ans)
solve()
