class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        rank = {}
        for i, x in enumerate(sorted(nums)):
            rank.setdefault(x, i)
        return [rank[x] for x in nums]
