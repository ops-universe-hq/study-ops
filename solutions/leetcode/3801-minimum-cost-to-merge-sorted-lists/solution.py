class Solution:
    def minMergeCost(self,lists):
        n=len(lists)
        dp=[0]*(1<<n)
        med=dp[:]
        for s in range(1,1<<n):
            arr=sorted(x for j in range(n) if s>>j&1 for x in lists[j])
            med[s]=arr[(len(arr)-1)//2]
            if s&(s-1)==0: continue
            a=(s-1)&s
            best=inf
            while a>(s^a):
                b=s^a
                best=min(best,dp[a]+dp[b]+abs(med[a]-med[b]))
                a=(a-1)&s
            dp[s]=best+len(arr)
        return dp[-1]
