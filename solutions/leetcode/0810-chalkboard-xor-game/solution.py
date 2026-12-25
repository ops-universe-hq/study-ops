class Solution:
    def xorGame(self, nums):
        from functools import reduce
        from operator import xor
        return len(nums)%2==0 or reduce(xor,nums)==0
