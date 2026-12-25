class Solution:
    def maximumProduct(self, nums: list[int], k: int) -> int:
        import heapq
        heapq.heapify(nums)
        for _ in range(k):heapq.heapreplace(nums,nums[0]+1)
        ans=1
        for x in nums:ans=ans*x%1000000007
        return ans
