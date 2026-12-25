class Solution:
    def findGCD(self, nums):
        from math import gcd
        return gcd(min(nums),max(nums))
