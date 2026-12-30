def build(s):
    go=[{}]
    link=[-1]
    length=[0]
    last=0
    for c in s:
        u=len(go)
        go.append({})
        length.append(length[last]+1)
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
            link.append(link[q])
            length.append(length[p]+1)
            link[q]=link[u]=v
            while p>=0 and go[p].get(c)==q:
                go[p][c]=v
                p=link[p]
    order=sorted(range(len(go)),key=length.__getitem__,reverse=True)
    g=bytearray(len(go))
    counts=[0]*27
    for u in order:
        mask=0
        for v in go[u].values(): mask|=1<<g[v]
        g[u]=(mask^(mask+1)).bit_length()-1
        counts[g[u]]+=length[u]-length[link[u]] if u else 1
    return go,order,g,counts
def pick(data,weights,k):
    go,order,g,_=data
    size=[0]*len(go)
    for u in order:
        z=weights[g[u]]
        for v in go[u].values(): z+=size[v]
        size[u]=z
    if size[0]<k:
        print("no solution")
        raise SystemExit
    u=0
    out=[]
    while k>weights[g[u]]:
        k-=weights[g[u]]
        for c in sorted(go[u]):
            v=go[u][c]
            if k<=size[v]:
                u=v
                out.append(c)
                break
            k-=size[v]
    print(''.join(out))
    return g[u],k
n,m,k=map(int,input().split())
a=input().strip()
b=input().strip()
counts=build(b)[3]
total=sum(counts)
x,k=pick(build(a),[total-v for v in counts],k)
pick(build(b),[int(i!=x) for i in range(27)],k)
