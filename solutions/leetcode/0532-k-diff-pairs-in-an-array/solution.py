class Solution:
    def findPairs(self,nums,k):
        from collections import Counter
        c=Counter(nums)
        if k==0: return sum(v>1 for v in c.values())
        return sum(x+k in c for x in c)
