class Solution:
    def hIndex(self, citations):
        lo, hi = 0, len(citations)
        while lo < hi:
            m = (lo + hi + 1) // 2
            if citations[m-1] >= m:
                lo = m
            else:
                hi = m - 1
        return lo
