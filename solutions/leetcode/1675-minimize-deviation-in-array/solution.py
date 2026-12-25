class Solution:
    def minimumDeviation(self, nums):
        from heapq import heapify,heapreplace
        h = [-x*(1+x%2) for x in nums]
        heapify(h)
        low = -max(h)
        best = -h[0]-low
        while h[0]%2==0:
            x = -h[0]//2
            low = min(low,x)
            heapreplace(h,-x)
            best = min(best,-h[0]-low)
        return best
