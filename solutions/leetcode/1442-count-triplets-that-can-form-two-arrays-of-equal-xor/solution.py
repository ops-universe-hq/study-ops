class Solution:
    def countTriplets(self,arr):
        from collections import Counter
        seen=Counter({0:1})
        sums=Counter()
        ans=s=0
        for i,x in enumerate(arr):
            s^=x
            ans+=seen[s]*i-sums[s]
            seen[s]+=1
            sums[s]+=i+1
        return ans
