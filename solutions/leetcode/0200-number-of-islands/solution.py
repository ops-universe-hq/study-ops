class Solution:
 def numIslands(self,grid:List[List[str]])->int:
  if not grid:return 0
  m=len(grid);n=len(grid[0]);ans=0
  for i in range(m):
   for j in range(n):
    if grid[i][j]=='1':
     ans+=1;stack=[(i,j)];grid[i][j]='0'
     while stack:
      r,c=stack.pop()
      for x,y in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
       if 0<=x<m and 0<=y<n and grid[x][y]=='1':grid[x][y]='0';stack.append((x,y))
  return ans
