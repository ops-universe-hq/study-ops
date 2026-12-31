from bisect import bisect_left,insort
s=input().strip()
k=int(input())
go=[{}]
link=[-1]
length=[0]
bags=[([],[])]
last=0
for i,c in enumerate(s):
    u=len(go)
    go.append({})
    length.append(i+1)
    bags.append(([-i],[]))
    link.append(0)
    p=last
    last=u
    while p>=0 and c not in go[p]:
        go[p][c]=u
        p=link[p]
    if p<0: continue
    q=go[p][c]
    if length[q]==length[p]+1: link[u]=q
    else:
        v=len(go)
        go.append(go[q].copy())
        bags.append(([],[]))
        length.append(length[p]+1)
        link.append(link[q])
        link[q]=link[u]=v
        while p>=0 and go[p].get(c)==q:
            go[p][c]=v
            p=link[p]
del go
ans=0
for u in sorted(range(1,len(link)),key=length.__getitem__,reverse=True):
    p=link[u]
    a,g=bags[u]
    if len(a)>=k:
        lo=max(length[p]+1,g[-k] if len(g)>=k else 1)
        hi=min(length[u],g[1-k]-1 if k>1 else length[u])
        ans+=max(0,hi-lo+1)
    bags[u]=None
    if not p: continue
    b,h=bags[p]
    if len(a)>len(b): a,g,b,h=b,h,a,g
    for x in a:
        j=bisect_left(b,x)
        if 0<j<len(b): h.pop(bisect_left(h,b[j]-b[j-1]))
        if j: insort(h,x-b[j-1])
        if j<len(b): insort(h,b[j]-x)
        b.insert(j,x)
    bags[p]=b,h
print(ans)
