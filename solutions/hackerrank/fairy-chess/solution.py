from itertools import accumulate
from array import array
import sys
read=sys.stdin.buffer.readline
P=1000000007
def solve():
    n,m,s=map(int,read().split())
    N=2*n-1
    rows=[[] for _ in range(N)]
    for i in range(n):
        for j,c in enumerate(read().strip()):
            if c==80: continue
            u=i+j
            v=i-j+n-1
            if c==76: start=(u,v)
            rows[u].append(v)
    if s>=N-1:
        print(pow(sum(map(len,rows)),m,P))
        return
    grid=[0]*N
    grid[start[0]]=1<<(64*start[1])
    ids=[[(v,max(0,v-s),min(N,v+s+1)) for v in row] for row in rows]
    L=N*8
    for _ in range(m):
        sums=[0]+list(accumulate(grid))
        new=[]
        for u,row in enumerate(ids):
            z=sums[min(N,u+s+1)]-sums[max(0,u-s)]
            if not z:
                new.append(0)
                continue
            acc=[0]+list(accumulate(memoryview(z.to_bytes(L,'little')).cast('Q')))
            b=[0]*N
            for v,l,r in row: b[v]=(acc[r]-acc[l])%P
            new.append(int.from_bytes(array('Q',b),'little'))
        grid=new
    print(sum(memoryview(sum(grid).to_bytes(L,'little')).cast('Q'))%P)
for _ in range(int(read())): solve()
