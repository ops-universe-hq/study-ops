class Solution:
    def hIndex(self,citations):
        n=len(citations)
        counts=[0]*(n+1)
        for x in citations: counts[min(n,x)]+=1
        total=0
        for h in range(n,-1,-1):
            total+=counts[h]
            if total>=h: return h
