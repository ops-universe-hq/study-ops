class Solution:
    def validPath(self, n, edges, source, destination):
        g=[[] for _ in range(n)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        seen={source}
        stack=[source]
        while stack:
            u=stack.pop()
            if u==destination: return True
            for v in g[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        return False
