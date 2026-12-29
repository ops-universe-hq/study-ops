class Solution:
    def resultArray(self, nums, k):
        dp = [0]*k
        ans = [0]*k
        for x in nums:
            nxt = [0]*k
            nxt[x%k] = 1
            for i,v in enumerate(dp):
                nxt[i*x%k] += v
            dp = nxt
            for i,v in enumerate(dp):
                ans[i] += v
        return ans
