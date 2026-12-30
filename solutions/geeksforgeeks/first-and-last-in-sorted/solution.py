class Solution:
    def find(self, arr, x):
        from bisect import bisect_left, bisect_right
        l = bisect_left(arr,x)
        return [l,bisect_right(arr,x)-1] if l < len(arr) and arr[l]==x else [-1,-1]
