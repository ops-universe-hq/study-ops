class Solution:
    def frogPosition(self, n, edges, t, target):
        adj = [[] for _ in range(n+1)]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        q = [(1,0,0,1.0)]
        for i,p,d,prob in q:
            children = [j for j in adj[i] if j!=p]
            if i==target:
                return prob if d==t or not children else 0
            if d<t:
                for j in children:
                    q.append((j,i,d+1,prob/len(children)))
        return 0.0
