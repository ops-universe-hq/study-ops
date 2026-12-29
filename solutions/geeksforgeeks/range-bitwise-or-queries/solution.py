class Solution:
    def updateQuery(self, n, queries):
        out = [0]*n
        for j in range(17):
            bit = 1 << j
            d = [0]*(n+1)
            for l,r,x in queries:
                if x & bit:
                    d[l-1] += 1
                    d[r] -= 1
            active = 0
            for i in range(n):
                active += d[i]
                if active:
                    out[i] |= bit
        return out
