class Solution:
    def maximumScore(self, nums, s):
        import heapq
        heap = []
        ans = 0
        for x,c in zip(nums,s):
            heapq.heappush(heap,-x)
            if c=='1':
                ans -= heapq.heappop(heap)
        return ans
