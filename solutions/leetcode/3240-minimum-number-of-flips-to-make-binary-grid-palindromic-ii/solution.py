class Solution:
    def minFlips(self, grid):
        m,n = len(grid),len(grid[0])
        ans = diff = pairs = 0
        for i in range(m//2):
            for j in range(n//2):
                x = grid[i][j]+grid[-1-i][j]+grid[i][-1-j]+grid[-1-i][-1-j]
                ans += min(x,4-x)
        if m%2:
            for j in range(n//2):
                x = grid[m//2][j]+grid[m//2][-1-j]
                diff += x==1
                pairs += x==2
        if n%2:
            for i in range(m//2):
                x = grid[i][n//2]+grid[-1-i][n//2]
                diff += x==1
                pairs += x==2
        if m%2 and n%2:
            ans += grid[m//2][n//2]
        return ans+diff+(2 if not diff and pairs%2 else 0)
