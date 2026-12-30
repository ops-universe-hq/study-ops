for _ in range(int(input())):
    n,a,b=map(int,input().split())
    s=input()
    dp=[i*a for i in range(n+1)]
    l=0
    for i in range(n):
        dp[i+1]=min(dp[i+1],dp[i]+a)
        l=max(0,l-1)
        while i+l<n and l<i and s.find(s[i:i+l+1],0,i)>=0: l+=1
        if l: dp[i+l]=min(dp[i+l],dp[i]+b)
    print(dp[n])
