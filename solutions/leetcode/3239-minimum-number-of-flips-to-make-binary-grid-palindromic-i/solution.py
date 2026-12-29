class Solution:
    def minFlips(self, grid):
        def changes(rows):
            return sum(sum(a!=b for a,b in zip(row,reversed(row)))//2 for row in rows)
        return min(changes(grid),changes(zip(*grid)))
