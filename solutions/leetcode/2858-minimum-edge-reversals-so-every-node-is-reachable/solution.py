class Solution:
    def minEdgeReversals(self, n, edges):
        graph = [[] for _ in range(n)]
        for a,b in edges:
            graph[a].append((b,0))
            graph[b].append((a,1))
        order = [(0,-1,0)]
        for node, parent, cost in order:
            for v, flip in graph[node]:
                if v != parent:
                    order.append((v,node,flip))
        ans = [0]*n
        ans[0] = sum(cost for _,_,cost in order)
        for node,parent,cost in order[1:]:
            ans[node] = ans[parent] + 1 - 2*cost
        return ans
