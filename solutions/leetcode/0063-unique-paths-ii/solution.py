class Solution:
 def uniquePathsWithObstacles(self,obstacleGrid:List[List[int]])->int:
  m=len(obstacleGrid);n=len(obstacleGrid[0]);dp=[0]*n;dp[0]=1
  for row in obstacleGrid:
   for j,x in enumerate(row):
    if x:dp[j]=0
    elif j:dp[j]+=dp[j-1]
  return dp[-1]
