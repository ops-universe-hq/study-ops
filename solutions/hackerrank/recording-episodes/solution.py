for _ in range(int(input())):
    n=int(input())
    a=[]
    for i in range(n):
        l,r,x,y=map(int,input().split())
        a.extend([(l,r),(x,y)])
    g=[1<<i for i in range(2*n)]
    for i,(l,r) in enumerate(a):
        for j,(x,y) in enumerate(a):
            if i//2!=j//2 and x<=r and l<=y:
                g[i]|=1<<(j^1)
    def ok(lo,hi):
        rows=g[2*lo:2*hi]
        for k in range(2*lo,2*hi):
            bit=1<<k
            v=rows[k-2*lo]
            rows=[x|v if x&bit else x for x in rows]
        for i in range(lo,hi):
            j=2*(i-lo)
            if rows[j]>>(2*i+1)&rows[j+1]>>(2*i)&1: return False
        return True
    best=left=0
    for i in range(n):
        while i+best<n and ok(i,i+best+1):
            best+=1
            left=i
    print(left+1,left+best)
