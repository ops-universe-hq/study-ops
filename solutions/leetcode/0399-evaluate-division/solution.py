class Solution:
    def calcEquation(self,equations,values,queries):
        from collections import defaultdict
        graph=defaultdict(dict)
        for (a,b),v in zip(equations,values):
            graph[a][b]=v
            graph[b][a]=1/v
        def solve(a,b):
            if a not in graph: return -1.0
            stack=[(a,1.0)]
            seen={a}
            while stack:
                u,val=stack.pop()
                if u==b: return val
                for v,k in graph[u].items():
                    if v not in seen:
                        seen.add(v)
                        stack.append((v,val*k))
            return -1.0
        return [solve(a,b) for a,b in queries]
