class Solution:
    def longestGoodSubsequence(self, nums):
        if not hasattr(Solution,'prime'):
            limit = 10**7
            p = bytearray([1])*limit
            p[0] = p[1] = 0
            for d in range(2,3163):
                if p[d]:
                    p[d*d::d] = bytes((limit-1-d*d)//d+1)
            Solution.prime = p
        p = Solution.prime
        dp = []
        for i,x in enumerate(nums):
            best = 0
            for j in range(i-1,-1,-1):
                if dp[j]>best and p[abs(x-nums[j])]:
                    best = dp[j]
            dp.append(best+1)
        return max(dp)
