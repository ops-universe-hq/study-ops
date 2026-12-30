class Solution:
    def minSum(self, arr):
        from heapq import heapify, heappop, heappush
        heapify(arr)
        total = 0
        while len(arr)>1:
            x = heappop(arr)+heappop(arr)
            total += x
            heappush(arr,x)
        return total
