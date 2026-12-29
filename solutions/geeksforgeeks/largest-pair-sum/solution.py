class Solution:
    def pairsum(self, arr):
        from heapq import nlargest
        return sum(nlargest(2,arr))
