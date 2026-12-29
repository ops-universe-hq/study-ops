class Solution:
    def numberOfSubmatrices(self, grid):
        xs = [0]*len(grid[0])
        ys = xs[:]
        ans = 0
        for row in grid:
            a = b = 0
            for j,v in enumerate(row):
                xs[j] += v=='X'
                ys[j] += v=='Y'
                a += xs[j]
                b += ys[j]
                ans += a==b and a>0
        return ans
