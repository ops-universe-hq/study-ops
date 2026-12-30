class Solution:
    def single(self, arr):
        l,r = 0,len(arr)-1
        while l < r:
            m = ((l+r)//2) & ~1
            if arr[m] == arr[m+1]:
                l = m+2
            else:
                r = m
        return arr[l]
