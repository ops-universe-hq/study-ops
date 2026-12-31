import sys
read=sys.stdin.buffer.readline
n=int(read())
colors=list(map(int,read().split()))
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
st=[0]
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
order=sorted(range(n),key=lo.__getitem__)
active={}
path=[]
above=[None]*n
size=[0]*n
outside={}
for u in order:
    while len(path)>=d[u]:
        v=path.pop()
        active[colors[v]]=above[v]
    path.append(u)
    c=colors[u]
    k=active.get(c)
    above[u]=k
    cnt=hi[u]-lo[u]+1
    if k is None:
        outside[c]=outside.get(c,n)-cnt
    else:
        size[path[k]]-=cnt
    active[c]=d[u]
for i in range(1,n):size[i]+=hi[i]-lo[i]+1
ans=[0]*n
base=n*len(outside)-sum(outside.values())
path=[]
for u in order:
    while len(path)>=d[u]:path.pop()
    path.append(u)
    k=above[u]
    restore=outside[colors[u]] if k is None else size[path[k]]
    ans[u]=(base if not u else ans[p[u]]-size[u])+restore
print(*ans,sep='\n')
