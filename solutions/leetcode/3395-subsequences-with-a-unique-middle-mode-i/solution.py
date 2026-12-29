class Solution:
    def subsequencesWithMiddleMode(self, nums):
        from collections import Counter
        from math import comb
        n = len(nums)
        left,right = Counter(),Counter(nums)
        ans = 0
        for i,x in enumerate(nums):
            right[x] -= 1
            a,b = left[x],right[x]
            l,r = i-a,n-i-1-b
            val = comb(i,2)*comb(n-i-1,2)-comb(l,2)*comb(r,2)
            for y in right:
                if y==x:
                    continue
                c,d = left[y],right[y]
                val -= a*(l*comb(d,2)+c*d*(r-d))
                val -= b*(r*comb(c,2)+d*c*(l-c))
            ans += val
            left[x] += 1
        return ans%1000000007
