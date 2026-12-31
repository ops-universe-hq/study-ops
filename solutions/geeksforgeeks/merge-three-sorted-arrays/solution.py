class Solution:
    def mergeThree(self, a, b, c):
        from heapq import merge
        return list(merge(a,b,c))
