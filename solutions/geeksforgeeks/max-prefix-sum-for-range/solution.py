class Solution:
    def maxPrefixSumQueries(self, arr, queries):
        from itertools import accumulate
        p = list(accumulate(arr, initial=0))
        table = [p[1:]]
        step = 1
        while step * 2 <= len(arr):
            a = table[-1]
            table.append(list(map(max, a, a[step:])))
            step *= 2
        out = []
        for l, r in queries:
            k = (r-l+1).bit_length()-1
            a = table[k]
            out.append(max(a[l], a[r+1-(1<<k)])-p[l])
        return out
