class Solution:
    def minScore(self, n, roads):
        g=[[] for _ in range(n+1)]
        for a,b,w in roads:
            g[a].append((b,w))
            g[b].append((a,w))
        seen={1}
        stack=[1]
        ans=10**9
        while stack:
            for v,w in g[stack.pop()]:
                ans=min(ans,w)
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        return ans
