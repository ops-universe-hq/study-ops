class Solution:
    def findFloor(self, arr, x):
        from bisect import bisect_right
        return bisect_right(arr,x)-1
