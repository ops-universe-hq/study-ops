class Solution:
    def maxHappyGroups(self, batchSize, groups):
        from functools import cache
        b = batchSize
        counts = [0]*b
        for v in groups:
            counts[v%b] += 1
        ans = counts[0]
        counts[0] = 0
        for i in range(1,b):
            k = min(counts[i],counts[b-i]) if i!=b-i else counts[i]//2
            ans += k
            counts[i] -= k
            counts[b-i] -= k
        @cache
        def dp(state,r):
            best = 0
            for i,c in enumerate(state):
                if c:
                    nxt = state[:i]+(c-1,)+state[i+1:]
                    best = max(best,(r==0)+dp(nxt,(r+i)%b))
            return best
        return ans+dp(tuple(counts),0)
