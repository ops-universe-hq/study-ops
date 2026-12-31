import sys
read=sys.stdin.buffer.readline
def solve():
    m,n=map(int,read().split())
    types=read().split()
    src=map(int,read().split())
    dst=map(int,read().split())
    N=1<<m.bit_length()
    trees=[([0]*(2*N),[0]*(2*N)) for _ in range(2)]
    events=[[] for _ in range(m+1)]
    for x,s,d in zip(types,src,dst):
        if s<d: events[d].append((x in (b'E',b'C'),s))
    ans=[]
    for i in range(1,m+1):
        if not events[i]: continue
        for group,s in events[i]:
            a,lazy=trees[group]
            j=N+s
            a[j]+=1
            while j>1:
                if j&1:
                    a[j-1]+=1
                    lazy[j-1]+=1
                j>>=1
                a[j]=lazy[j]+max(a[2*j],a[2*j+1])
        best=max(trees[0][0][1],trees[1][0][1])
        ans.extend([i]*(best-len(ans)))
        for a,lazy in trees:
            j=N+i
            while j and a[j]<best:
                a[j]=best
                j>>=1
    print(*(ans+[-1]*(n-len(ans))))
for _ in range(int(read())): solve()
