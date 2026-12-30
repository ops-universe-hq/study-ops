class Solution:
    def findElement(self, arr, ranges, x):
        for l,r in reversed(ranges):
            if l <= x <= r:
                x = r if x == l else x-1
        return arr[x]
