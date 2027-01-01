import sys,heapq
input=sys.stdin.buffer.readline
def solve():
    n=int(input())
    a=[0]+list(map(int,input().split()))
    m=int(input())
    edges=[tuple(map(int,input().split())) for _ in range(m)]
    ids={u:i for i,u in enumerate(sorted({u for u,v,c in edges}))}
    k=len(ids)
    if not k:
        print(sum(a)*(n-1))
        return
    base=[a[u] for u in ids]
    ans=(sum(a)-sum(base))*(n-1)
    inc=[[] for _ in ids]
    changes={}
    for u,v,c in edges:
        i=ids[u]
        changes.setdefault(v,[]).append((i,c))
        if v in ids:
            inc[ids[v]].append((i,c))
    inf=10**16
    for u in ids:
        a[u]=inf
    a[0]=inf
    cheap=min(a)
    via=[cheap]*k
    if cheap<inf:
        blocked={}
        for u,v,c in edges:
            if v not in ids:
                blocked.setdefault(ids[u],{})[v]=c
        candidates=heapq.nsmallest(m+1,((d,v) for v,d in enumerate(a) if d<inf)) if blocked else []
        for i,ed in blocked.items():
            via[i]=min(c+a[v] for v,c in ed.items())
            for d,v in candidates:
                if v not in ed:
                    via[i]=min(via[i],d+base[i])
                    break
    backup=[base[i]+cheap for i in range(k)]
    if cheap<inf:
        for i in blocked:
            backup[i]=via[i]
    initial=list(map(min,base,backup))
    def dist(t):
        d=initial.copy()
        for i,c in changes.get(t,()):
            d[i]=min(c,backup[i])
        if t in ids:
            d[ids[t]]=0
        h=list(zip(d,range(k)))
        heapq.heapify(h)
        pending=[i for i in range(k) if d[i]>base[i]]
        while h:
            x,j=heapq.heappop(h)
            if x!=d[j]: continue
            if pending:
                bad={i for i,c in inc[j]}
                left=[]
                for i in pending:
                    y=x+base[i]
                    if d[i]<=y: continue
                    if i in bad:
                        left.append(i)
                    else:
                        d[i]=y
                        heapq.heappush(h,(y,i))
                pending=left
            for i,c in inc[j]:
                y=x+c
                if y<d[i]:
                    d[i]=y
                    heapq.heappush(h,(y,i))
        return d
    if n>len(changes):
        d=dist(-1)
        ans+=sum(d)*(n-len(changes))-sum(d[i] for u,i in ids.items() if u not in changes)
    for t in changes:
        ans+=sum(dist(t))
    print(ans)
for _ in range(int(input())):
    solve()
