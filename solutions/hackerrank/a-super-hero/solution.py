from bisect import bisect_left
import sys
read=sys.stdin.buffer.readline
for _ in range(int(read())):
    n,m=map(int,read().split())
    power=[list(map(int,read().split())) for i in range(n)]
    dp=[0]
    ammo=[0]
    inf=10**20
    for row in power:
        pairs=sorted(zip(ammo,dp))
        a=[]
        pre=[inf]
        for x,v in pairs:
            a.append(x)
            pre.append(min(pre[-1],v-x))
        suf=[inf]*(len(a)+1)
        for j in range(len(a)-1,-1,-1):
            suf[j]=min(suf[j+1],pairs[j][1])
        dp=[]
        for p in row:
            j=bisect_left(a,p)
            dp.append(min(suf[j],p+pre[j]))
        ammo=list(map(int,read().split()))
    print(min(dp))
