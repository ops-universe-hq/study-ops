class Solution:
    def findInMountainArray(self, target, mountain_arr):
        from functools import cache
        get = cache(mountain_arr.get)
        n = mountain_arr.length()
        l,r = 0,n-1
        while l<r:
            m = (l+r)//2
            if get(m)<get(m+1):
                l = m+1
            else:
                r = m
        peak = l
        for l,r,sign in ((0,peak,1),(peak+1,n-1,-1)):
            while l<=r:
                m = (l+r)//2
                if get(m)==target:
                    return m
                if (get(m)-target)*sign<0:
                    l = m+1
                else:
                    r = m-1
        return -1
