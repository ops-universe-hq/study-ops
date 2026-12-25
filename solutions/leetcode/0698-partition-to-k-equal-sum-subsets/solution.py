class Solution:
    def canPartitionKSubsets(self,nums,k):
        from functools import cache
        t,r=divmod(sum(nums),k)
        if r or max(nums)>t: return False
        nums.sort(reverse=True)
        @cache
        def go(mask,rem):
            if not mask: return True
            last=-1
            for i,x in enumerate(nums):
                if x==last or x>rem or not mask&(1<<i): continue
                if go(mask^(1<<i),rem-x or t): return True
                last=x
                if rem==t: break
            return False
        return go((1<<len(nums))-1,t)
