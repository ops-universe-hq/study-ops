class Solution:
    def maximizeSum(self, nums, k):
        gains = [int(''.join(sorted(str(x),reverse=True)))-x for x in nums]
        gains.sort()
        return sum(nums)+sum(gains[-k:])
