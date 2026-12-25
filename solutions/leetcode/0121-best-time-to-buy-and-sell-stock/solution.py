class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low=10**10; ans=0
        for p in prices: low=min(low,p); ans=max(ans,p-low)
        return ans
