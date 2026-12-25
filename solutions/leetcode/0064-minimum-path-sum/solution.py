class Solution:
 def minPathSum(self,grid:List[List[int]])->int:
  m=len(grid);n=len(grid[0])
  for i in range(m):
   for j in range(n):
    if i==j==0:continue
    grid[i][j]+=min(grid[i-1][j] if i else 10**15,grid[i][j-1] if j else 10**15)
  return grid[-1][-1]
