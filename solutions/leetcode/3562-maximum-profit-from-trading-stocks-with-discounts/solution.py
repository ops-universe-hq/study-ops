class Solution:
    def maxProfit(self,n,present,future,hierarchy,budget):
        g=[[] for _ in present]
        for u,v in hierarchy: g[u-1].append(v-1)
        def dfs(u):
            sub=[[0]*(budget+1) for _ in range(2)]
            for v in g[u]:
                child=dfs(v)
                for a,b in zip(sub,child):
                    for j in range(budget,-1,-1):
                        a[j]=max(a[j-t]+b[t] for t in range(j+1))
            res=[]
            for cost in (present[u],present[u]//2):
                a=sub[0][:]
                for j in range(cost,budget+1):
                    a[j]=max(a[j],sub[1][j-cost]+future[u]-cost)
                res.append(a)
            return res
        return dfs(0)[0][-1]
