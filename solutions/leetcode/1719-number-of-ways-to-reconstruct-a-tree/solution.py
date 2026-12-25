class Solution:
    def checkWays(self, pairs):
        from collections import defaultdict
        g = defaultdict(set)
        for a,b in pairs:
            g[a].add(b)
            g[b].add(a)
        root = max(g,key=lambda x:len(g[x]))
        if len(g[root])!=len(g)-1:
            return 0
        ans = 1
        for x,adj in g.items():
            if x==root:
                continue
            parents = [y for y in adj if len(g[y])>=len(adj)]
            if not parents:
                return 0
            p = min(parents,key=lambda y:len(g[y]))
            if not (adj-{p})<=g[p]:
                return 0
            if len(adj)==len(g[p]):
                ans = 2
        return ans
