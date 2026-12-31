class Solution:
    def distinctIds(self, arr, m):
        from collections import Counter
        counts = sorted(Counter(arr).values())
        left = len(counts)
        for n in counts:
            if n>m:
                break
            m -= n
            left -= 1
        return left
