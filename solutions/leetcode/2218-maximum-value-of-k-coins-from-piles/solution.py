class Solution:
    def maxValueOfCoins(self, piles: list[list[int]], k: int) -> int:
        dp=[0]+[-10**15]*k
        for pile in piles:
            prefix=[0]
            for x in pile:prefix.append(prefix[-1]+x)
            nxt=[-10**15]*(k+1)
            for used in range(k+1):
                if dp[used]<0:continue
                for take in range(min(len(pile),k-used)+1):nxt[used+take]=max(nxt[used+take],dp[used]+prefix[take])
            dp=nxt
        return dp[k]
