class Solution:
    def countTriplets(self, arr):
        from bisect import bisect_left, bisect_right, insort
        left = []
        right = sorted(arr)
        total = 0
        for x in arr:
            right.pop(bisect_left(right,x))
            total += bisect_left(left,x)*(len(right)-bisect_right(right,x))
            insort(left,x)
        return total
