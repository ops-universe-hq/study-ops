class Solution:
    def maxNonDecreasingLength(self, nums1, nums2):
        a = b = best = 1
        for i in range(1,len(nums1)):
            x,y = nums1[i-1],nums2[i-1]
            def extend(v):
                return 1+max(a if x<=v else 0,b if y<=v else 0)
            a,b = extend(nums1[i]),extend(nums2[i])
            best = max(best,a,b)
        return best
