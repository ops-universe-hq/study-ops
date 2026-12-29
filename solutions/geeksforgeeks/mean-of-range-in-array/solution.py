class Solution:
    def findMean(self, arr, queries):
        from itertools import accumulate
        p = list(accumulate(arr, initial=0))
        return [(p[r+1]-p[l])//(r-l+1) for l,r in queries]
