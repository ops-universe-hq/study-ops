import sys
input=sys.stdin.buffer.readline
for _ in range(int(input())):
    n,m,k=map(int,input().split())
    p=n-max(0,(n-2*(m+k)+k-1)//k)*k
    left=m-max(0,(p+1)//2-k)
    while p<n:
        nxt=p+((p-2*m+k-1)//k)*k
        if nxt>n:break
        left=m-max(0,p-nxt//2)
        p=nxt
    print(p,left)
