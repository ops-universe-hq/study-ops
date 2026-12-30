class Solution:
    def maxScore(self,nums1,nums2,k):
        n,m=len(nums1),len(nums2)
        dp=[[0]*(m+1) for _ in range(n+1)]
        for t in range(1,k+1):
            cur=[[-inf]*(m+1) for _ in range(n+1)]
            for i in range(t,n+1):
                for j in range(t,m+1):
                    v=dp[i-1][j-1]+nums1[i-1]*nums2[j-1]
                    cur[i][j]=max(cur[i-1][j],cur[i][j-1],v)
            dp=cur
        return dp[n][m]
