class Solution:
    def countZeroes(self, arr):
        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid]:
                lo = mid + 1
            else:
                hi = mid
        return len(arr) - lo
