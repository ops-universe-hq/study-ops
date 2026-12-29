class Solution:
    def maxDistance(self,nums1,nums2):
        j=best=0
        for i,x in enumerate(nums1):
            while j<len(nums2) and nums2[j]>=x: j+=1
            best=max(best,j-i-1)
        return best
