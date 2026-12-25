class Solution:
    def singleNumber(self, nums):
        once = twice = 0
        for x in nums:
            once = (once ^ x) & ~twice
            twice = (twice ^ x) & ~once
        return once
