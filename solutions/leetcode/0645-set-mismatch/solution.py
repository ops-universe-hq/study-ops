class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        seen = set()
        dup = 0
        for x in nums:
            if x in seen: dup = x
            seen.add(x)
        return [dup, (len(nums) * (len(nums)+1)) // 2 - sum(seen)]
