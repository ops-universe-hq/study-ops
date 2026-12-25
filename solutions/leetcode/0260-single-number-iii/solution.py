class Solution:
    def singleNumber(self,nums):
        xor=0
        for x in nums: xor^=x
        mask=xor & -xor
        a=0
        for x in nums:
            if x&mask: a^=x
        return [a,a^xor]
