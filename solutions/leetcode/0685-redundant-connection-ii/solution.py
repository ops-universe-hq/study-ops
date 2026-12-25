class Solution:
    def findRedundantDirectedConnection(self, edges):
        incoming = {}
        first = second = None
        for e in edges:
            a,b = e
            if b in incoming:
                first,second = incoming[b],e
            incoming[b] = e
        p = list(range(len(edges)+1))
        def find(x):
            while x!=p[x]:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for e in edges:
            if e is second:
                continue
            a,b = map(find,e)
            if a==b:
                return first or e
            p[a] = b
        return second
