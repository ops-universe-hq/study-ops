class Solution:
    def countMajoritySubarrays(self,nums,target):
        count=Counter({0:1})
        ans=less=s=0
        for x in nums:
            if x==target:
                less+=count[s]
                s+=1
            else:
                s-=1
                less-=count[s]
            ans+=less
            count[s]+=1
        return ans
