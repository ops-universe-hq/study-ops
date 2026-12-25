class Solution:
    def maxSlidingWindow(self, nums, k):
        from collections import deque
        q = deque()
        result = []
        for i, x in enumerate(nums):
            while q and q[0] <= i-k:
                q.popleft()
            while q and nums[q[-1]] <= x:
                q.pop()
            q.append(i)
            if i >= k-1:
                result.append(nums[q[0]])
        return result
