class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        from collections import Counter
        count = Counter(nums)
        result = 0
        for c in count.values():
            result += c * (c - 1) // 2
        return result
