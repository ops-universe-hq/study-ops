class Solution:
    def xorAfterQueries(self, nums, queries):
        for l,r,k,v in queries:
            for i in range(l,r+1,k):
                nums[i] = nums[i]*v%1000000007
        ans = 0
        for x in nums:
            ans ^= x
        return ans
