class Solution:
    def maxRatings(self, units):
        if len(units[0]) == 1:
            return sum(row[0] for row in units)
        rows = [sorted(row) for row in units]
        second = [row[1] for row in rows]
        return sum(second)-min(second)+min(row[0] for row in rows)
