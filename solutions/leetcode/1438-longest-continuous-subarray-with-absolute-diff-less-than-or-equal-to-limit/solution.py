class Solution:
    def longestSubarray(self,nums,limit):
        from collections import deque
        hi,lo=deque(),deque()
        l=best=0
        for r,x in enumerate(nums):
            while hi and hi[-1]<x: hi.pop()
            while lo and lo[-1]>x: lo.pop()
            hi.append(x)
            lo.append(x)
            while hi[0]-lo[0]>limit:
                if nums[l]==hi[0]: hi.popleft()
                if nums[l]==lo[0]: lo.popleft()
                l+=1
            best=max(best,r-l+1)
        return best
