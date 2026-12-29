class Solution:
    def countDistinctIntegers(self, nums):
        return len(set(nums)|{int(str(x)[::-1]) for x in nums})
