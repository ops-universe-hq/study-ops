class Solution:
    def maximumPoints(self, enemyEnergies, currentEnergy):
        low = min(enemyEnergies)
        if currentEnergy<low:
            return 0
        return (currentEnergy+sum(enemyEnergies)-low)//low
