class Solution:
    def minChanges(self, nums, k):
        from collections import Counter
        dp = [0]+[len(nums)]*1023
        for i in range(k):
            a = nums[i::k]
            nxt = [min(dp)+len(a)]*1024
            for x,cnt in Counter(a).items():
                cost = len(a)-cnt
                for j in range(1024):
                    v = dp[j^x]+cost
                    if v<nxt[j]:
                        nxt[j] = v
            dp = nxt
        return dp[0]
