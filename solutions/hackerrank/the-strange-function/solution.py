import sys
from math import gcd
n,*a=map(int,sys.stdin.buffer.read().split())
ans=0
def cross(left,right):
    global ans
    groups=[]
    m=-10**30
    g=s=h=t=j=0
    for i in left:
        x=a[i]
        s+=x
        g=gcd(g,x)
        if x>m:
            m=x
            while j<len(right) and a[right[j]]<=m:
                y=a[right[j]]
                j+=1
                t+=y
                h=gcd(h,y)
                if groups and groups[-1][0]==h:
                    if t>groups[-1][1]:
                        groups[-1]=(h,t)
                else:
                    groups.append((h,t))
        base=s-m
        for d,best in groups:
            if base+best>0:
                v=gcd(g,d)*(base+best)
                if v>ans:
                    ans=v
step=1
while step<n:
    for l in range(0,n-step,step*2):
        r=min(n,l+2*step)
        mid=l+step
        left=range(mid-1,l-1,-1)
        right=range(mid,r)
        cross(left,right)
        cross(right,left)
    step*=2
print(ans)
