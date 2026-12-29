import sys
from itertools import accumulate
input=sys.stdin.readline
for _ in range(int(input())):
    input()
    a=list(map(int,input().split()))
    print(*(int(x==m) for x,m in zip(a,accumulate(a,max))))
