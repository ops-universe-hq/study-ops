def solve(s):
    n=len(s)
    ans=0
    for j in range(1,n):
        dp=[1]*(n+1)
        for i in range(j-1,-1,-1):
            c=s[i]
            if c==s[j]: ans+=dp[j+1]
            z=0
            last=1
            for k in range(n-1,j,-1):
                if c==s[k]: z+=last
                last=dp[k]
                dp[k]+=z
    return ans%1000000007
for _ in range(int(input())): print(solve(input().strip()))
