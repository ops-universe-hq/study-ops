class Solution:
    def makeConnected(self,n,connections):
        if len(connections)<n-1: return -1
        parent=list(range(n))
        def root(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        for a,b in connections:
            parent[root(a)]=root(b)
        return len({root(i) for i in range(n)})-1
