class Solution:
    def matrixScore(self,grid):
        m,n=len(grid),len(grid[0])
        total=0
        for j in range(n):
            ones=sum(row[0]==row[j] for row in grid)
            total=2*total+max(ones,m-ones)
        return total
