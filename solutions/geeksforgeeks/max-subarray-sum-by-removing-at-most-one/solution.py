class Solution:
    def maxSumSubarray(self, arr):
        best = keep = arr[0]
        skip = float('-inf')
        for x in arr[1:]:
            skip = max(keep,skip+x)
            keep = max(x,keep+x)
            best = max(best,skip,keep)
        return best
