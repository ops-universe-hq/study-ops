class Solution:
    def arrayNesting(self,nums):
        seen=set()
        best=0
        for i in range(len(nums)):
            start=len(seen)
            while i not in seen:
                seen.add(i)
                i=nums[i]
            best=max(best,len(seen)-start)
        return best
