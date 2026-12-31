class Solution:
    def countZero(self, n, arr):
        rows,cols = set(),set()
        out = []
        for r,c in arr:
            rows.add(r)
            cols.add(c)
            out.append((n-len(rows))*(n-len(cols)))
        return out
