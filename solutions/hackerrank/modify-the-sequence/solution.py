from bisect import bisect_right
import sys
data=iter(map(int,sys.stdin.buffer.read().split()))
n=next(data)
tails=[]
for pos,x in enumerate(data,1):
    slack=x-pos
    if slack<0: continue
    j=bisect_right(tails,slack)
    if j==len(tails):
        tails.append(slack)
    else:
        tails[j]=slack
print(n-len(tails))
