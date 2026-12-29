class Solution:
    def countPairs(self,deliciousness):
        from collections import Counter
        counts=Counter()
        powers=[1<<i for i in range(22)]
        ans=0
        for x in deliciousness:
            ans+=sum(counts[p-x] for p in powers)
            counts[x]+=1
        return ans%1000000007
