class Solution:
    def maxGCDScore(self,nums,k):
        ans=0
        for i,x in enumerate(nums):
            g=x
            low=x&-x
            cnt=0
            for j in range(i,len(nums)):
                y=nums[j]
                t=y&-y
                if t<low: low,cnt=t,0
                if t==low: cnt+=1
                g=gcd(g,y)
                score=(j-i+1)*g
                if cnt<=k: score*=2
                if score>ans: ans=score
        return ans
