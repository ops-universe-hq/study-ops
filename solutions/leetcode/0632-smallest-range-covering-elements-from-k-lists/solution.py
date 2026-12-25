class Solution:
    def smallestRange(self, nums):
        from heapq import heapify,heapreplace
        heap = [(a[0],i,0) for i,a in enumerate(nums)]
        heapify(heap)
        high = max(a[0] for a in nums)
        left,right = heap[0][0],high
        while True:
            low,i,j = heap[0]
            if high-low<right-left:
                left,right = low,high
            if j+1==len(nums[i]):
                return [left,right]
            x = nums[i][j+1]
            high = max(high,x)
            heapreplace(heap,(x,i,j+1))
