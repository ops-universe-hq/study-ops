class Solution:
    def minAbsoluteSumDiff(self,nums1,nums2):
        from bisect import bisect_left
        a=sorted(nums1)
        best=total=0
        for x,y in zip(nums1,nums2):
            v=abs(x-y)
            total+=v
            i=bisect_left(a,y)
            if i: best=max(best,v-abs(a[i-1]-y))
            if i<len(a): best=max(best,v-abs(a[i]-y))
        return (total-best)%1000000007
