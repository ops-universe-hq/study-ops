class Solution:
    def countRestrictedPaths(self,n,edges):
        from heapq import heappop,heappush
        g=[[] for _ in range(n+1)]
        for a,b,w in edges:
            g[a].append((b,w))
            g[b].append((a,w))
        d=[float('inf')]*(n+1)
        d[n]=0
        dp=[0]*(n+1)
        dp[n]=1
        h=[(0,n)]
        while h:
            dist,i=heappop(h)
            if dist!=d[i]: continue
            for j,w in g[i]:
                if d[j]<dist: dp[i]+=dp[j]
                if dist+w<d[j]:
                    d[j]=dist+w
                    heappush(h,(d[j],j))
            dp[i]%=1000000007
        return dp[1]
