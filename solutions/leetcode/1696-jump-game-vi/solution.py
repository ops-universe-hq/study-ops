class Solution:
    def maxResult(self,nums,k):
        from collections import deque
        d=deque([0])
        for i in range(1,len(nums)):
            while d[0]<i-k: d.popleft()
            nums[i]+=nums[d[0]]
            while d and nums[d[-1]]<=nums[i]: d.pop()
            d.append(i)
        return nums[-1]
