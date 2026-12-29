class Solution:
    def smallestSubarrays(self, nums):
        last = [-1]*31
        ans = [1]*len(nums)
        for i in range(len(nums)-1,-1,-1):
            x = nums[i]
            while x:
                bit = x&-x
                last[bit.bit_length()-1] = i
                x -= bit
            ans[i] = max(i,max(last))-i+1
        return ans
