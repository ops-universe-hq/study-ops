class Solution:
    def findMinHeightTrees(self,n,edges):
        if n==1: return [0]
        g=[set() for _ in range(n)]
        for x,y in edges:
            g[x].add(y)
            g[y].add(x)
        leaves=[i for i in range(n) if len(g[i])==1]
        while n>2:
            n-=len(leaves)
            nxt=[]
            for i in leaves:
                j=g[i].pop()
                g[j].remove(i)
                if len(g[j])==1: nxt.append(j)
            leaves=nxt
        return leaves
