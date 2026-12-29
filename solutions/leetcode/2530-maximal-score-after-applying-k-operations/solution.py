class Solution:
    def maxKelements(self, nums, k):
        import heapq
        heap = [-x for x in nums]
        heapq.heapify(heap)
        score = 0
        for _ in range(k):
            score -= heapq.heapreplace(heap,heap[0]//3)
        return score
