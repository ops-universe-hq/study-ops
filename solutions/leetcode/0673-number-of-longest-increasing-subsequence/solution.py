class Solution:
    def findNumberOfLIS(self,nums):
        n=len(nums)
        lengths=[1]*n
        counts=[1]*n
        for i,x in enumerate(nums):
            for j in range(i):
                if nums[j]>=x: continue
                size=lengths[j]+1
                if size>lengths[i]:
                    lengths[i]=size
                    counts[i]=counts[j]
                elif size==lengths[i]: counts[i]+=counts[j]
        best=max(lengths)
        return sum(c for l,c in zip(lengths,counts) if l==best)
