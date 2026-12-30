class Solution:
    def countGoodSubarrays(self,nums):
        last={}
        dp={}
        ans=0
        for i,x in enumerate(nums):
            last[x]=i
            nxt={x:i}
            for v,l in dp.items(): nxt[v|x]=l
            dp=nxt
            r=i
            for v,l in dp.items():
                ans+=max(0,min(r,last.get(v,-1))-l+1)
                r=l-1
        return ans
