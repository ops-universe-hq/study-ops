class Solution:
    def minMoves2(self,nums):
        median=sorted(nums)[len(nums)//2]
        return sum(abs(x-median) for x in nums)
