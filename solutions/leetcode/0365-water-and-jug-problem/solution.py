class Solution:
    def canMeasureWater(self,x,y,target):
        from math import gcd
        return target==0 or target<=x+y and target%gcd(x,y)==0
