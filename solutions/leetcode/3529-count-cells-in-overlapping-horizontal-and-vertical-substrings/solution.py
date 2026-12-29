class Solution:
    def countCells(self, grid, pattern):
        m,n = len(grid),len(grid[0])
        def covered(text):
            diff = [0]*(len(text)+1)
            i = text.find(pattern)
            while i>=0:
                diff[i] += 1
                diff[i+len(pattern)] -= 1
                i = text.find(pattern,i+1)
            from itertools import accumulate
            return list(accumulate(diff))
        h = covered(''.join(map(''.join,grid)))
        v = covered(''.join(map(''.join,zip(*grid))))
        return sum(h[r*n+c]>0 and v[c*m+r]>0 for r in range(m) for c in range(n))
