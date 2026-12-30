class Solution:
    def countOnes(self, arr):
        l,r = 0,len(arr)
        while l < r:
            mid = (l+r)//2
            if arr[mid]:
                l = mid+1
            else:
                r = mid
        return l
