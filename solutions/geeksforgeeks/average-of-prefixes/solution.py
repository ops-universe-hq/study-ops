class Solution:
    def prefixAvg(self, arr):
        from itertools import accumulate
        return [s//i for i,s in enumerate(accumulate(arr),1)]
