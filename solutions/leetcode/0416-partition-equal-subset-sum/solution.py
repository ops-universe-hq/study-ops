class Solution:
    def canPartition(self,nums):
        s=sum(nums)
        if s%2: return False
        bits=1
        for x in nums: bits|=bits<<x
        return bool(bits>>(s//2)&1)
