class Solution:
    def minimumOperationsToWriteY(self, grid):
        n = len(grid)
        mid = n//2
        counts = [[0]*3 for _ in range(2)]
        for i,row in enumerate(grid):
            for j,x in enumerate(row):
                on = (i<mid and j in (i,n-1-i)) or (i>=mid and j==mid)
                counts[on][x] += 1
        return n*n-max(counts[0][a]+counts[1][b] for a in range(3) for b in range(3) if a!=b)
