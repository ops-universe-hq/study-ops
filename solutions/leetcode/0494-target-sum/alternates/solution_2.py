class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        from collections import Counter
        dp=Counter({0:1})
        for x in nums:
            nxt=Counter()
            for total,c in dp.items():nxt[total+x]+=c;nxt[total-x]+=c
            dp=nxt
        return dp[target]
