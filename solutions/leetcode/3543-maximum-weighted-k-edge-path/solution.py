class Solution:
    def maxWeight(self, n, edges, k, t):
        dp = [1]*n
        mask = (1<<t)-1
        for _ in range(k):
            nxt = [0]*n
            for a,b,w in edges:
                nxt[b] |= (dp[a]<<w)&mask
            dp = nxt
        return max(dp).bit_length()-1
