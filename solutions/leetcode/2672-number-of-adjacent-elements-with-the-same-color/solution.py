class Solution:
    def colorTheArray(self, n, queries):
        colors = [0]*(n+2)
        res = []
        pairs = 0
        for i,c in queries:
            i += 1
            old = colors[i]
            for v in (colors[i-1],colors[i+1]):
                pairs += (v == c) - (old != 0 and v == old)
            colors[i] = c
            res.append(pairs)
        return res
