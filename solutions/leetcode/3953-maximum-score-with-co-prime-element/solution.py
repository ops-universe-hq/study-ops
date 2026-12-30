class Solution:
    def maxScore(self,nums,maxVal):
        m=max(maxVal,max(nums))
        freq=[0]*(m+1)
        for x in nums: freq[x]+=1
        mu=[1]*(m+1)
        for i in range(2,m+1):
            if mu[i]==1 and all(i%j for j in range(2,isqrt(i)+1)):
                for j in range(i,m+1,i): mu[j]*=-1
                for j in range(i*i,m+1,i*i): mu[j]=0
        bad=[0]*(m+1)
        for d in range(2,m+1):
            if mu[d]:
                count=-mu[d]*sum(freq[d::d])
                if count:
                    for j in range(d,m+1,d): bad[j]+=count
        ans=int(freq[1]>0)
        for x in range(2,m+1):
            if freq[x]: ans=max(ans,x-bad[x]+1)
            elif x<=maxVal: ans=max(ans,x-max(1,bad[x]))
        return ans
