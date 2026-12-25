import heapq

class Solution:
    def getMedian(self, arr: list[int]) -> list[float]:
        max_heap = []  # stores the smaller half (inverted values for max-heap)
        min_heap = []  # stores the larger half
        res = []

        for x in arr:
            if not max_heap or x <= -max_heap[0]:
                heapq.heappush(max_heap, -x)
            else:
                heapq.heappush(min_heap, x)

            # Balance the heaps
            if len(max_heap) > len(min_heap) + 1:
                heapq.heappush(min_heap, -heapq.heappop(max_heap))
            elif len(min_heap) > len(max_heap):
                heapq.heappush(max_heap, -heapq.heappop(min_heap))

            # Calculate median
            if len(max_heap) == len(min_heap):
                res.append(( -max_heap[0] + min_heap[0] ) / 2.0)
            else:
                res.append(float(-max_heap[0]))

        return res
