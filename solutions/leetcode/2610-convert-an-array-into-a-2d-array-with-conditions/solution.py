class Solution:
    def findMatrix(self, nums):
        from collections import Counter
        freq = Counter()
        rows = []
        for x in nums:
            if freq[x]==len(rows):
                rows.append([])
            rows[freq[x]].append(x)
            freq[x] += 1
        return rows
