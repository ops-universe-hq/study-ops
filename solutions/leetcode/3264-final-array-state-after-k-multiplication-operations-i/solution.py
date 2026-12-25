class Solution:
    def getFinalState(self, nums: list[int], k: int, multiplier: int) -> list[int]:
        for _ in range(k):
            i=min(range(len(nums)),key=lambda j:nums[j]);nums[i]*=multiplier
        return nums
