class Solution:
    def isInterleave(self, s1, s2, s3):
        m,n=len(s1),len(s2)
        if m+n!=len(s3): return False
        dp=[True]+[False]*n
        for i in range(m+1):
            for j in range(n+1):
                if not i+j: continue
                c=s3[i+j-1]
                a=i>0 and dp[j] and s1[i-1]==c
                b=j>0 and dp[j-1] and s2[j-1]==c
                dp[j]=a or b
        return dp[n]
