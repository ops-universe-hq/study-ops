class Solution:
    def maximumSetSize(self, nums1, nums2):
        a,b = set(nums1),set(nums2)
        k = len(nums1)//2
        return min(len(a|b),min(k,len(a))+min(k,len(b)))
