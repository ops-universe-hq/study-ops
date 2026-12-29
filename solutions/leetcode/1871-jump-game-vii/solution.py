class Solution:
    def canReach(self,s,minJump,maxJump):
        dp=[False]*len(s)
        dp[0]=True
        count=0
        for i in range(minJump,len(s)):
            count+=dp[i-minJump]
            if i>maxJump: count-=dp[i-maxJump-1]
            dp[i]=s[i]=='0' and count>0
        return dp[-1]
