class Solution:
    def isPossible(self, n, edges):
        g=[set() for _ in range(n+1)]
        for x,y in edges:
            g[x].add(y)
            g[y].add(x)
        odd=[i for i in range(1,n+1) if len(g[i])%2]
        if not odd: return True
        if len(odd)==2:
            a,b=odd
            return b not in g[a] or len(g[a]|g[b])<n
        if len(odd)!=4: return False
        a,b,c,d=odd
        return any(x not in g[a] and y not in g[z]
                   for x,y,z in [(b,c,d),(c,b,d),(d,b,c)])
