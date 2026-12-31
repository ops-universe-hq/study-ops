class Solution:
    def dominantPairs(self, arr):
        from bisect import bisect_right
        m = len(arr)//2
        b = sorted(arr[m:])
        return sum(bisect_right(b,x//5) for x in arr[:m])
