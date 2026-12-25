class Solution:
 def coinChange(self,coins:List[int],amount:int)->int:
  dp=[amount+1]*(amount+1);dp[0]=0
  for x in coins:
   for a in range(x,amount+1):dp[a]=min(dp[a],dp[a-x]+1)
  return dp[amount] if dp[amount]<=amount else -1
