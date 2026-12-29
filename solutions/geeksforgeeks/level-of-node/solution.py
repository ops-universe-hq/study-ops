class Solution:
    def nodeLevel(self, adj, x):
        from collections import deque
        q = deque([(0,0)])
        seen = {0}
        while q:
            u, d = q.popleft()
            if u == x:
                return d
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append((v,d+1))
        return -1
