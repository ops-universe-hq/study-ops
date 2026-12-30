class Solution:
    def totalScore(self, hp, damage, requirement):
        from bisect import bisect_left
        from itertools import accumulate
        prefix = list(accumulate(damage,initial=0))
        ans = 0
        for i,r in enumerate(requirement,1):
            ans += i-bisect_left(prefix,prefix[i]+r-hp,0,i)
        return ans
