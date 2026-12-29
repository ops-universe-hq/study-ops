class Solution:
    def minOperations(self, nums, k):
        import heapq
        heapq.heapify(nums)
        ops = 0
        while nums[0]<k:
            x = heapq.heappop(nums)
            heapq.heapreplace(nums,2*x+nums[0])
            ops += 1
        return ops
