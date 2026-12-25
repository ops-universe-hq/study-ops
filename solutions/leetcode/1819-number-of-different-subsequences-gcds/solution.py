class Solution:
    def countDifferentSubsequenceGCDs(self, nums):
        from math import gcd
        s = set(nums)
        n = max(s)
        ans = len(s)
        for i in range(1,n//2+1):
            if i in s:
                continue
            g = 0
            for j in range(i*2,n+1,i):
                if j in s:
                    g = gcd(g,j)
                    if g==i:
                        ans += 1
                        break
        return ans
