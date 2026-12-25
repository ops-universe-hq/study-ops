class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for numIndex, num in enumerate(nums):
            needed = target - num
            if(needed in seen):
                return [seen[needed], numIndex]
            seen[num] = numIndex
