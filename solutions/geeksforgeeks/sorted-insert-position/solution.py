class Solution:
    def searchInsertK(self, arr, k):
        from bisect import bisect_left
        return bisect_left(arr,k)
