class Solution:
    def maximumAND(self,nums,k,m):
        ans=0
        for j in range((max(nums)+k).bit_length()-1,-1,-1):
            t=ans|(1<<j)
            costs=[]
            for x in nums:
                d=(t&~x).bit_length()
                mask=(1<<d)-1
                costs.append((t&mask)-(x&mask))
            costs.sort()
            if sum(costs[:m])<=k: ans=t
        return ans
