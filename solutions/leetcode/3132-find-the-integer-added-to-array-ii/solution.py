class Solution:
    def minimumAddedInteger(self, nums1, nums2):
        nums1.sort()
        nums2.sort()
        for v in reversed(nums1[:3]):
            x = nums2[0]-v
            j = 0
            for a in nums1:
                if a+x==nums2[j]:
                    j += 1
                    if j==len(nums2):
                        return x
