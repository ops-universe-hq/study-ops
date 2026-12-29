class Solution:
    def maximumLength(self, nums):
        odd = sum(x%2 for x in nums)
        runs = 1+sum(a%2!=b%2 for a,b in zip(nums,nums[1:]))
        return max(odd,len(nums)-odd,runs)
