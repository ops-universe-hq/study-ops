class Solution:
    def getBiggestThree(self,grid):
        m,n=len(grid),len(grid[0])
        values=set()
        for i in range(m):
            for j in range(n):
                values.add(grid[i][j])
                for k in range(1,min(i+1,m-i,j+1,n-j)):
                    total=0
                    for t in range(k):
                        total+=grid[i-k+t][j+t]+grid[i+t][j+k-t]
                        total+=grid[i+k-t][j-t]+grid[i-t][j-k+t]
                    values.add(total)
        return sorted(values,reverse=True)[:3]
