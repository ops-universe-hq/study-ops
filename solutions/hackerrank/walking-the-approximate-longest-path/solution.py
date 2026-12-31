import sys,random,time
read=sys.stdin.buffer.readline
n,m=map(int,read().split())
g=[[] for _ in range(n+1)]
for _ in range(m):
    a,b=map(int,read().split())
    g[a].append(b)
    g[b].append(a)
random.seed(77)
limit=time.process_time()+2.8
def run():
    degree=list(map(len,g))
    ends=[i for i in range(1,n+1) if degree[i]==1]
    best=[]
    while time.process_time()<limit and len(best)<n:
        p=[random.choice(ends) if ends else random.randint(1,n)]
        pos=[-1]*(n+1)
        rem=degree.copy()
        stuck=0
        while stuck<max(100,min(5*n,1500)):
            u=p[-1]
            if pos[u]<0:
                pos[u]=len(p)-1
                for v in g[u]: rem[v]-=1
                stuck=0
                if len(p)==n: return p
            opts=[v for v in g[u] if pos[v]<0]
            if opts:
                v=min(opts,key=lambda v:rem[v]+random.random())
                p.append(v)
                continue
            stuck+=1
            if stuck%16==0 and time.process_time()>limit: break
            turns=[pos[v]+1 for v in g[u] if pos[v]<len(p)-2]
            if not turns or (p[0] not in ends and random.random()<0.13):
                j=0
            else:
                good=[j for j in turns if rem[p[j]]]
                j=random.choice(good or turns)
            p[j:]=p[j:][::-1]
            for i in range(j,len(p)): pos[p[i]]=i
        if len(p)>len(best): best=p
    return best
path=run()
print(len(path))
print(*path)
