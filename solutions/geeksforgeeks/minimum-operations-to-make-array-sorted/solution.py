class Solution:
    def minOperations(self, arr):
        from heapq import heappush, heapreplace
        heap = []
        cost = 0
        for x in arr:
            heappush(heap,x)
            if heap[0] < x:
                cost += x - heapreplace(heap,x)
        return cost
