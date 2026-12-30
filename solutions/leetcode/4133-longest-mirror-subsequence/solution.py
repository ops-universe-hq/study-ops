class Solution:
    def longestMirrorSubsequence(self,nums):
        n=len(nums)
        def build(a):
            dp=[1]+[0]*(n//2)
            rows=[dp[:]]
            for x in a:
                for i in range(n//2,0,-1):
                    dp[i]|=dp[i-1]<<(x+20)
                rows.append(dp[:])
            return rows
        left=build(nums)
        right=build(nums[::-1])
        for length in range(n,0,-1):
            k=length//2
            for i in range(k,n-length+k+1):
                if left[i][k]&right[n-i-length%2][k]: return length
