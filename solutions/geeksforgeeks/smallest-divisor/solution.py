class Solution:
    def smallestDivisor(self, arr, k):
        l,r = 1,max(arr)
        while l < r:
            m = (l+r)//2
            if sum((x+m-1)//m for x in arr) <= k:
                r = m
            else:
                l = m+1
        return l
