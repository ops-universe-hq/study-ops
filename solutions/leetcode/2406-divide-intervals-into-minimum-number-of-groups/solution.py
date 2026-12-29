class Solution:
    def minGroups(self, intervals):
        from heapq import heappush,heapreplace
        heap = []
        for a,b in sorted(intervals):
            if heap and heap[0]<a:
                heapreplace(heap,b)
            else:
                heappush(heap,b)
        return len(heap)
