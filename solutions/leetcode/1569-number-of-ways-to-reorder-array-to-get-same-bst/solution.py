class Solution:
    def numOfWays(self, nums):
        from math import comb
        def count(a):
            if len(a)<3:
                return 1
            l = [x for x in a if x<a[0]]
            r = [x for x in a if x>a[0]]
            return comb(len(a)-1,len(l))*count(l)*count(r)%1000000007
        return (count(nums)-1)%1000000007
