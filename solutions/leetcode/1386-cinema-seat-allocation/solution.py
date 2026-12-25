class Solution:
    def maxNumberOfFamilies(self, n, reservedSeats):
        rows = {}
        for r, c in reservedSeats:
            rows.setdefault(r,set()).add(c)
        total = 2*(n-len(rows))
        for row in rows.values():
            sides = row.isdisjoint(range(2,6)) + row.isdisjoint(range(6,10))
            total += sides or row.isdisjoint(range(4,8))
        return total
