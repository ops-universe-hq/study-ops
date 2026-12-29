class Solution:
    def findMissing(self, arr):
        d = min(arr[1]-arr[0],arr[-1]-arr[-2],key=abs)
        lo,hi = 0,len(arr)
        while lo<hi:
            mid = (lo+hi)//2
            if arr[mid]==arr[0]+mid*d:
                lo = mid+1
            else:
                hi = mid
        return arr[0]+lo*d
