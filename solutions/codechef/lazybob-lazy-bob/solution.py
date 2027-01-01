import sys
input=sys.stdin.buffer.readline
def solve(a,m):
    n=len(a)
    order=sorted(range(n),key=a.__getitem__)
    prev=[0]*n
    nxt=[0]*n
    for i,j in enumerate(order):
        prev[j]=order[i-1]
        nxt[order[i-1]]=j
    best=n
    for j in range(n-1,0,-1):
        u=prev[j]
        v=nxt[j]
        left=(a[j]-a[u])%m
        right=(a[v]-a[j])%m
        best=min(best,j+2*min(left,max(0,right-1)))
        prev[v]=u
        nxt[u]=v
    return n+best
for _ in range(int(input())):
    n,m=map(int,input().split())
    print(solve(list(map(int,input().split())),m))
