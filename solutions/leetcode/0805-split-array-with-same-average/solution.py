class Solution:
    def splitArraySameAverage(self, nums):
        n,s = len(nums),sum(nums)
        dp = [1]+[0]*(n//2)
        for x in nums:
            for j in range(n//2,0,-1):
                dp[j] |= dp[j-1]<<x
        for j in range(1,len(dp)):
            if s*j%n==0 and dp[j]>>(s*j//n)&1:
                return True
        return False
