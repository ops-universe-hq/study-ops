class Solution:
    def islandPerimeter(self, grid):
        ans=0
        for i,row in enumerate(grid):
            for j,x in enumerate(row):
                if x:
                    ans+=4
                    if i and grid[i-1][j]: ans-=2
                    if j and row[j-1]: ans-=2
        return ans
