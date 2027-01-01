import sys
from heapq import heappop,heappush
input=sys.stdin.buffer.readline
def solve(a):
    h=[]
    for x in reversed(a):
        heappush(h,(-x,x,1,0))
        w=t=0
        length=1
        while h and h[0][1]*length>w*h[0][2]:
            _,v,l,c=heappop(h)
            t+=c+length*v
            length+=l
            w+=v
        heappush(h,(-w/length,w,length,t))
    now=-1
    ans=0
    while h:
        _,v,l,c=heappop(h)
        ans+=now*v+c
        now+=l
    return ans
for _ in range(int(input())):
    input()
    print(solve(list(map(int,input().split()))))
