class Solution:
    def minOperations(self, nums):
        count = 0
        for i in range(len(nums)-2):
            if not nums[i]:
                nums[i+1] ^= 1
                nums[i+2] ^= 1
                count += 1
        return count if all(nums[-2:]) else -1
