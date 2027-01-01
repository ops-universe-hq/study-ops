import sys
input=sys.stdin.buffer.readline
MOD=2500000001
def solve():
    n,m,k=map(int,input().split())
    points=[tuple(map(int,input().split())) for _ in range(k)]
    if n>m:n,m=m,n
    else:points=[(y,x) for x,y in points]
    points.sort()
    xs=[0]*k
    ds=[0]*k
    diff=[0]*(n+m+2)
    for row in range(1,n+1):
        top=-1
        for x,y in points:
            d=abs(y-row)
            if top>=0 and ds[top]+x-xs[top]<=d:continue
            while top>=0 and d+x-xs[top]<=ds[top]:
                top-=1
            top+=1
            xs[top]=x
            ds[top]=d
        diff[ds[0]+xs[0]]-=1
        diff[ds[top]+m-xs[top]+1]-=1
        for j in range(top+1):
            d=ds[j]
            diff[d]+=1
            diff[d+1]+=1
            if j:
                v=d+ds[j-1]+xs[j]-xs[j-1]
                diff[(v+1)//2]-=1
                diff[v//2+1]-=1
    total=n*m
    count=covered=0
    num=den=1
    for i in range(n+m):
        count+=diff[i]
        covered+=count
        if covered==total:break
        num=num*(covered-i)%MOD
        den=den*(total-i)%MOD
    return num*pow(den,-1,MOD)%MOD
for _ in range(int(input())):
    print(solve())
