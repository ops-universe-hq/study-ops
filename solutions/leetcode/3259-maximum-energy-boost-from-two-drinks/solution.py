class Solution:
    def maxEnergyBoost(self, energyDrinkA: list[int], energyDrinkB: list[int]) -> int:
        a0=b0=0;a1=b1=0
        for x,y in zip(energyDrinkA,energyDrinkB):
            na=x+max(a1,b0);nb=y+max(b1,a0)
            a0,a1=a1,na;b0,b1=b1,nb
        return max(a1,b1)
