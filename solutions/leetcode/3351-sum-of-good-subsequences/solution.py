class Solution:
    def sumOfGoodSubsequences(self, nums):
        from collections import Counter
        count,total = Counter(),Counter()
        m = 1000000007
        for x in nums:
            c = 1+count[x-1]+count[x+1]
            v = x*c+total[x-1]+total[x+1]
            count[x] = (count[x]+c)%m
            total[x] = (total[x]+v)%m
        return sum(total.values())%m
