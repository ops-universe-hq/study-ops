class Solution:
    def numOfBurgers(self,tomatoSlices,cheeseSlices):
        if tomatoSlices%2: return []
        j=tomatoSlices//2-cheeseSlices
        if not 0<=j<=cheeseSlices: return []
        return [j,cheeseSlices-j]
