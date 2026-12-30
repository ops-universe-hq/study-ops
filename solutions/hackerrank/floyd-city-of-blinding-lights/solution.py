import sys
read=sys.stdin.buffer.readline
def solve():
    n,m=map(int,read().split())
    inf=10**18
    d=[[inf]*n for _ in range(n)]
    for _ in range(m):
        u,v,w=map(int,read().split())
        d[u-1][v-1]=w
    for i in range(n): d[i][i]=0
    for k,row in enumerate(d):
        for a in d:
            z=a[k]
            if z==inf: continue
            for j,v in enumerate(row):
                if z+v<a[j]: a[j]=z+v
    for _ in range(int(read())):
        u,v=map(int,read().split())
        x=d[u-1][v-1]
        print(-1 if x==inf else x)
solve()
