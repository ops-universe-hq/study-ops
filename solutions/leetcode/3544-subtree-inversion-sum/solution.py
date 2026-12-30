class Solution:
    def subtreeInversionSum(self,edges,nums,k):
        n = len(nums)
        g = [[] for _ in nums]
        for u,v in edges:
            g[u].append(v)
            g[v].append(u)
        par = [-1]*n
        order = [0]
        for u in order:
            for v in g[u]:
                if v!=par[u]:
                    par[v]=u
                    order.append(v)
        dp = [None]*n
        for u in reversed(order):
            a = [nums[u]]*k
            b = [-nums[u]]*k
            for v in g[u]:
                if v==par[u]: continue
                x,y = dp[v]
                for j in range(k):
                    a[j]+=x[j]
                    b[j]+=y[j]
                dp[v]=None
            dp[u] = ([max(a[0],b[-1])]+a[:-1],[max(b[0],a[-1])]+b[:-1])
        return dp[0][0][0]
