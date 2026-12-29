class Solution:
    def minEatingSpeed(self,piles,h):
        lo,hi=1,max(piles)
        while lo<hi:
            m=(lo+hi)//2
            if sum((p+m-1)//m for p in piles)>h: lo=m+1
            else: hi=m
        return lo
