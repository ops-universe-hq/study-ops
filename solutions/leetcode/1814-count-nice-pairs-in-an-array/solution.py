class Solution:
    def countNicePairs(self,nums):
        from collections import Counter
        seen=Counter()
        ans=0
        for x in nums:
            d=x-int(str(x)[::-1])
            ans+=seen[d]
            seen[d]+=1
        return ans%1000000007
