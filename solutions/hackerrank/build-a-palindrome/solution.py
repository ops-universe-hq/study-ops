def ranks(s):
    n=len(s)
    a=list(range(n))
    r=list(map(ord,s))
    k=1
    while k<n:
        pairs=list(zip(r,r[k:]+[-1]*k))
        a.sort(key=pairs.__getitem__)
        t=[0]*n
        for i,j in zip(a,a[1:]):
            t[j]=t[i]+(pairs[i]!=pairs[j])
        r=t
        if r[a[-1]]==n-1: break
        k*=2
    return a,r
def best(s,t):
    nxt=[{}]
    link=[-1]
    length=[0]
    last=0
    for c in t:
        u=len(nxt)
        nxt.append({})
        length.append(length[last]+1)
        link.append(0)
        p=last
        last=u
        while p>=0 and c not in nxt[p]:
            nxt[p][c]=u
            p=link[p]
        if p<0: continue
        q=nxt[p][c]
        if length[q]==length[p]+1: link[u]=q
        else:
            v=len(nxt)
            nxt.append(nxt[q].copy())
            link.append(link[q])
            length.append(length[p]+1)
            link[q]=link[u]=v
            while p>=0 and nxt[p].get(c)==q:
                nxt[p][c]=v
                p=link[p]
    n=len(s)
    pal=[0]*(n+1)
    x='^#'+'#'.join(s)+'#$'
    rad=[0]*len(x)
    center=end=0
    for i in range(1,len(x)-1):
        r=min(end-i,rad[2*center-i]) if i<end else 0
        while x[i-r-1]==x[i+r+1]: r+=1
        rad[i]=r
        if i+r>end: center,end=i,i+r
        j=(i-r)//2
        pal[j]=max(pal[j],r)
    for i in range(1,n): pal[i]=max(pal[i],pal[i-1]-2)
    rank=ranks(s)[1]
    u=l=size=start=0
    for i,c in enumerate(s,1):
        while u and c not in nxt[u]:
            u=link[u]
            l=length[u]
        if c not in nxt[u]: continue
        u=nxt[u][c]
        l+=1
        z=2*l+pal[i]
        if z>size or z==size and rank[i-l]<rank[start]:
            size,start=z,i-l
    h=s[start:start+(size+1)//2]
    return h+h[:size//2][::-1]
for _ in range(int(input())):
    a,b=input().strip(),input().strip()[::-1]
    print(min(best(a,b),best(b,a),key=lambda x:(-len(x),x)) or -1)
