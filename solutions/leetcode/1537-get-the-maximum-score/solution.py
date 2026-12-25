class Solution:
    def maxSum(self, nums1, nums2):
        i = j = a = b = 0
        while i<len(nums1) and j<len(nums2):
            x,y = nums1[i],nums2[j]
            if x<y:
                a += x
                i += 1
            elif y<x:
                b += y
                j += 1
            else:
                a = b = max(a,b)+x
                i += 1
                j += 1
        return max(a+sum(nums1[i:]),b+sum(nums2[j:]))%1000000007
