class Solution:
    def maximumGap(self,nums):
        n=len(nums)
        if n<2: return 0
        a,b=min(nums),max(nums)
        step=max(1,(b-a+n-2)//(n-1))
        buckets=[[b,a] for _ in range((b-a)//step+1)]
        for x in nums:
            p=buckets[(x-a)//step]
            p[0]=min(x,p[0])
            p[1]=max(x,p[1])
        best=0
        prev=a
        for lo,hi in buckets:
            if lo<=hi:
                best=max(best,lo-prev)
                prev=hi
        return best
