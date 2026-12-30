class Solution:
    def minRemovals(self, nums, target):
        dp = {0:0}
        for x in nums:
            target ^= x
            for mask,count in list(dp.items()):
                key = mask^x
                dp[key] = min(dp.get(key,41),count+1)
        return dp.get(target,-1)
