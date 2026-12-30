s='#'+input().strip()
edges=[{},{}]
link=[0,0]
size=[-1,0]
count=[0,0]
u=1
for i in range(1,len(s)):
    c=s[i]
    while s[i-size[u]-1]!=c: u=link[u]
    if c not in edges[u]:
        v=len(size)
        edges[u][c]=v
        edges.append({})
        size.append(size[u]+2)
        count.append(0)
        if size[v]==1: link.append(1)
        else:
            p=link[u]
            while s[i-size[p]-1]!=c: p=link[p]
            link.append(edges[p][c])
    u=edges[u][c]
    count[u]+=1
ans=0
for u in range(len(size)-1,1,-1):
    k=count[u]
    ans+=k*(k-1)//2
    count[link[u]]+=k
print(ans%1000000007)
