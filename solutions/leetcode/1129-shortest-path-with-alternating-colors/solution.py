class Solution:
    def shortestAlternatingPaths(self, n, redEdges, blueEdges):
        from collections import deque
        g=[[[] for _ in range(n)] for _ in range(2)]
        for c,edges in enumerate((redEdges,blueEdges)):
            for a,b in edges: g[c][a].append(b)
        q=deque([(0,0,0),(0,1,0)])
        seen=set()
        ans=[-1]*n
        while q:
            u,c,d=q.popleft()
            if (u,c) in seen: continue
            seen.add((u,c))
            if ans[u]<0: ans[u]=d
            for v in g[c][u]: q.append((v,1-c,d+1))
        return ans
