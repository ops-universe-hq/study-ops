import sys
input=sys.stdin.buffer.readline
def solve(p):
    n=len(p)-1
    head=[0]*(n+1)
    link=[0]*(n+1)
    dep=[0]*(n+1)
    for i in range(2,n+1):
        u=p[i]
        link[i]=head[u]
        head[u]=i
        dep[i]=dep[u]+1
    start=[0]*(n+1)
    end=[0]*(n+1)
    t=0
    stack=[1]
    while stack:
        u=stack.pop()
        if u<0:
            end[-u]=t
            continue
        t+=1
        start[u]=t
        stack.append(-u)
        j=head[u]
        while j:
            stack.append(j)
            j=link[j]
    jump=[p]
    for _ in range(max(dep).bit_length()):
        a=jump[-1]
        jump.append([a[x] for x in a])
    levels=range(len(jump)-1,-1,-1)
    bit=[0]*(n+1)
    def count(i):
        s=0
        while i:
            s+=bit[i]
            i&=i-1
        return s
    c=1
    child=0
    r=0
    ans=0
    out=[]
    for v in range(1,n+1):
        pos=start[v]
        inside=child and start[child]<=pos<=end[child]
        u=child if inside else c
        if start[u]<=pos<=end[u]:
            d=dep[v]-dep[u]
        else:
            w=u
            for j in levels:
                z=jump[j][w]
                if z and not start[z]<=pos<=end[z]:
                    w=z
            d=dep[v]+dep[u]-2*dep[p[w]]
        if d<=r:
            ans+=d+r+int(bool(child))
        else:
            if not child:
                if start[c]<=pos<=end[c]:
                    child=v
                    steps=d-1
                    while steps:
                        child=jump[(steps&-steps).bit_length()-1][child]
                        steps&=steps-1
                    inside=True
                else:
                    child=c
                    c=p[c]
                    inside=False
                odd=True
            else:
                odd=False
            size=count(end[child])-count(start[child]-1)
            ans+=(v-1-size if inside else size)+r+(0 if odd else 1)
            if not odd:
                c=u
                child=0
                r+=1
        out.append(ans)
        while pos<=n:
            bit[pos]+=1
            pos+=pos&-pos
    return out
for _ in range(int(input())):
    n=int(input())
    print(*solve([0,0]+list(map(int,input().split()))))
