class Solution:
    def numberOfSubsequences(self, nums):
        from math import gcd
        counts = {}
        total = 0
        for r in range(4,len(nums)-2):
            b = nums[r-2]
            for a in nums[:r-3]:
                g = gcd(a,b)
                key = (a//g,b//g)
                counts[key] = counts.get(key,0)+1
            c = nums[r]
            for d in nums[r+2:]:
                g = gcd(c,d)
                total += counts.get((d//g,c//g),0)
        return total
