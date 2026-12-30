from itertools import accumulate
n,k,l=map(int,input().split())
a=set(map(int,input().split()))
b=set(map(int,input().split()))
M=1000000007
d=[1]
for i in range(1,n):
    up=i in a or i+1 in b
    down=i in b or i+1 in a
    if up and down:
        print(0)
        raise SystemExit
    if up: d=[0]+[v%M for v in accumulate(d)]
    elif down: d=[v%M for v in accumulate(reversed(d))][::-1]+[0]
    else: d=[sum(d)%M]*(i+1)
print(sum(d)%M)
