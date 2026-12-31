class Solution:
    def querySum(self,arr,queries):
        from itertools import accumulate
        p=list(accumulate(arr,initial=0))
        return [p[r]-p[l-1] for l,r in queries]
