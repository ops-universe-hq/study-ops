class Solution:
    def maxDotProduct(self, nums1, nums2):
        dp = [float('-inf')]*(len(nums2)+1)
        for x in nums1:
            prev = dp
            dp = [float('-inf')]
            for j,y in enumerate(nums2):
                dp.append(max(prev[j+1], dp[-1], x*y + max(0,prev[j])))
        return dp[-1]
