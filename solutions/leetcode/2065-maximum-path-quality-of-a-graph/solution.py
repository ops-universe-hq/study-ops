class Solution:
    def maximalPathQuality(self, values, edges, maxTime):
        g=[[] for _ in values]
        for a,b,w in edges:
            g[a].append((b,w))
            g[b].append((a,w))
        seen=[0]*len(g)
        best=0
        def dfs(u,t,s):
            nonlocal best
            if not seen[u]: s+=values[u]
            if not u: best=max(best,s)
            seen[u]+=1
            for v,w in g[u]:
                if w<=t: dfs(v,t-w,s)
            seen[u]-=1
        dfs(0,maxTime,0)
        return best
