n,k=map(int,input().split())
k=min(k,n-k)
a=sorted(map(int,input().split()))
inf=10**30
dp=[0]+[inf]*k
for i,x in enumerate(a):
    for j in range(min(i+1,k),max(0,i+1-n+k)-1,-1):
        y=dp[j]+x*(2*j-k)
        if j:
            z=dp[j-1]+x*(2*(i-j+1)-(n-k))
            if z<y: y=z
        dp[j]=y
print(dp[k])
