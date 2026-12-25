from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q = deque()
        out = []
        for i, x in enumerate(nums):
            while q and q[0] <= i-k: q.popleft()
            while q and nums[q[-1]] <= x: q.pop()
            q.append(i)
            if i >= k-1: out.append(nums[q[0]])
        return out
