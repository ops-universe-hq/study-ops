class Solution:
    def maxProfit(self,prices):
        hold=-float('inf')
        rest=sold=0
        for x in prices:
            hold,rest,sold=max(hold,rest-x),max(rest,sold),hold+x
        return max(rest,sold)
