def solve(n,c):
    k=(c+n-1)//n
    if k>n:return
    d=k*n-c
    z=max(0,(2*d-n+2)//3)
    y=d-3*z
    if y<0:
        z-=3
        if z<0 or k<4:return
        tail=[1,z+1,z+3,n-2*z-5]
    else:
        tail=[z,z+y,n-2*z-y]
    while tail[0]==0:tail.pop(0)
    if len(tail)>k:return
    return [0]*(k-len(tail))+tail
import sys
input=sys.stdin.buffer.readline
for _ in range(int(input())):
    n,c=map(int,input().split())
    a=solve(n,c)
    if not a:print(-1)
    else:
        print(sum(i*i*x for i,x in enumerate(a,1)))
        print(len(a))
        print(*a)
