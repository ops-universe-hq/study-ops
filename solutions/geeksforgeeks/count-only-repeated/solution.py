class Solution:
    def findRepeating(self, arr):
        count = len(arr)-arr[-1]+arr[0]
        if count <= 1:
            return [-1,-1]
        l,r = 0,len(arr)-1
        while l < r:
            m = (l+r)//2
            if arr[m]==arr[0]+m:
                l = m+1
            else:
                r = m
        return [arr[l],count]
