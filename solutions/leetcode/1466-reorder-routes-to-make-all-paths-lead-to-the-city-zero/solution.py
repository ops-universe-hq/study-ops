class Solution:
    def minReorder(self,n,connections):
        g=[[] for _ in range(n)]
        for a,b in connections:
            g[a].append((b,1))
            g[b].append((a,0))
        stack=[(0,-1)]
        total=0
        while stack:
            i,p=stack.pop()
            for j,c in g[i]:
                if j!=p:
                    total+=c
                    stack.append((j,i))
        return total
