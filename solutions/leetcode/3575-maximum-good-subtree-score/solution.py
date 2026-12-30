class Solution:
    def goodSubtreeSum(self,vals,par):
        n=len(vals)
        children=[[] for _ in vals]
        for i in range(1,n): children[par[i]].append(i)
        total=0
        def dfs(u):
            nonlocal total
            dp={0:0}
            s=str(vals[u])
            if len(s)==len(set(s)):
                dp[sum(1<<int(c) for c in s)]=vals[u]
            for v in children[u]:
                b=dfs(v)
                nxt=dp.copy()
                for x,a in dp.items():
                    for y,c in b.items():
                        if not x&y and a+c>nxt.get(x|y,0):
                            nxt[x|y]=a+c
                dp=nxt
            total+=max(dp.values())
            return dp
        dfs(0)
        return total%1000000007
