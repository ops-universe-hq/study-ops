class Solution:
    def shortestSubarray(self, nums, k):
        from collections import deque
        q = deque([(0,0)])
        s = 0
        ans = len(nums)+1
        for i,x in enumerate(nums,1):
            s += x
            while q and s-q[0][1]>=k:
                ans = min(ans,i-q.popleft()[0])
            while q and q[-1][1]>=s:
                q.pop()
            q.append((i,s))
        return ans if ans<=len(nums) else -1
