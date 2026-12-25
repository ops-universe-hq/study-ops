class Solution:
    def constrainedSubsetSum(self, nums, k):
        from collections import deque
        q = deque()
        best = nums[0]
        for i,x in enumerate(nums):
            while q and q[0][0]<i-k:
                q.popleft()
            v = x+max(0,q[0][1] if q else 0)
            best = max(best,v)
            while q and q[-1][1]<=v:
                q.pop()
            q.append((i,v))
        return best
