class Solution:
    def assignEdgeWeights(self, edges):
        graph = [[] for _ in range(len(edges)+2)]
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        stack = [(1,0,0)]
        depth = 0
        while stack:
            u,p,d = stack.pop()
            depth = max(depth,d)
            for v in graph[u]:
                if v!=p:
                    stack.append((v,u,d+1))
        return pow(2,depth-1,1000000007)
