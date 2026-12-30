class Solution:
    def minInitialStrength(self, monsters, boosts):
        diff = [0]*(len(monsters)+1)
        for l,r,v in boosts:
            diff[l] += v
            diff[r+1] -= v
        bonus = spent = initial = 0
        for i,x in enumerate(monsters):
            bonus += diff[i]
            spent += x
            if x > bonus:
                initial = max(initial,spent-bonus)
        return initial
