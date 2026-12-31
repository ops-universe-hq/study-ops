class Solution:
    def countGoodArrays(self, nums):
        mod = 1000000007
        dp = [0]+[1]*nums[0]+[0,0]
        for x in nums[1:]:
            end = min(x,len(dp)-2)
            dp = [0]+[(dp[i-1]+dp[i]+dp[i+1])%mod for i in range(1,end+1)]+[0,0]
        return sum(dp)%mod
