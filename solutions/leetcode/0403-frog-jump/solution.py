class Solution:
    def canCross(self, stones: List[int]) -> bool:
        if stones[1]!=1:return False
        pos=set(stones);dp={x:set() for x in stones};dp[0].add(0)
        for x in stones:
            for k in dp[x]:
                for d in (k-1,k,k+1):
                    if d>0 and x+d in pos:dp[x+d].add(d)
        return bool(dp[stones[-1]])
