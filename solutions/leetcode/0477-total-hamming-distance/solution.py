class Solution:
    def totalHammingDistance(self, nums: list[int]) -> int:
        n=len(nums)
        return sum(sum((x>>b)&1 for x in nums)*(n-sum((x>>b)&1 for x in nums)) for b in range(32))
