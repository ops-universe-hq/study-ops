class Solution:
    def getMaximumConsecutive(self,coins):
        reach=0
        for x in sorted(coins):
            if x>reach+1: break
            reach+=x
        return reach+1
