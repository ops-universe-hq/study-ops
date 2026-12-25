class Solution:
    def findLength(self,nums1,nums2):
        dp=[0]*(len(nums2)+1)
        ans=0
        for x in nums1:
            for j in range(len(nums2),0,-1):
                dp[j]=dp[j-1]+1 if x==nums2[j-1] else 0
                if dp[j]>ans: ans=dp[j]
        return ans
