class Solution:
    def minSum(self, nums1, nums2):
        x,y = nums1.count(0),nums2.count(0)
        a,b = sum(nums1)+x,sum(nums2)+y
        if (a<b and not x) or (b<a and not y):
            return -1
        return max(a,b)
