class Solution:
    def maxTwoEvents(self, events):
        import heapq
        heap = []
        best = ans = 0
        for start,end,value in sorted(events):
            while heap and heap[0][0]<start:
                best = max(best,heapq.heappop(heap)[1])
            ans = max(ans,best+value)
            heapq.heappush(heap,(end,value))
        return ans
