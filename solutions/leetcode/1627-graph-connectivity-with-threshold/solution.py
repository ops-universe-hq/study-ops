class Solution:
    def areConnected(self, n, threshold, queries):
        p = list(range(n+1))
        def root(i):
            while p[i]!=i:
                p[i] = p[p[i]]
                i = p[i]
            return i
        for i in range(threshold+1,n//2+1):
            r = root(i)
            for j in range(2*i,n+1,i):
                p[root(j)] = r
        return [root(a)==root(b) for a,b in queries]
