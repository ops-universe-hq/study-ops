class Solution:
    def maxSlidingWindow(self, nums, k):
        q = []
        head = 0
        result = []
        for i, value in enumerate(nums):
            while head < len(q) and q[head] <= i - k:
                head += 1
            while len(q) > head and nums[q[-1]] <= value:
                q.pop()
            q.append(i)
            if i >= k - 1:
                result.append(nums[q[head]])
        return result
