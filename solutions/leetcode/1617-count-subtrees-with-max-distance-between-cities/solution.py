class Solution:
    def countSubgraphsForEachDiameter(self, n, edges):
        adj = [0]*n
        for a,b in edges:
            adj[a-1] |= 1<<(b-1)
            adj[b-1] |= 1<<(a-1)
        def bfs(start,mask):
            layer = start
            d = -1
            while layer:
                d += 1
                mask ^= layer
                last = layer&-layer
                nxt = 0
                while layer:
                    bit = layer&-layer
                    nxt |= adj[bit.bit_length()-1]
                    layer ^= bit
                layer = nxt&mask
            return last,d,mask
        ans = [0]*(n-1)
        for s in range(1,1<<n):
            if s&(s-1):
                i,d,left = bfs(s&-s,s)
                if not left:
                    ans[bfs(i,s)[1]-1] += 1
        return ans
