class Solution:
    def largestDivisibleSubset(self,nums):
        nums.sort()
        dp=[]
        for i,x in enumerate(nums):
            prev=max((dp[j] for j in range(i) if x%nums[j]==0),key=len,default=[])
            dp.append(prev+[x])
        return max(dp,key=len)
