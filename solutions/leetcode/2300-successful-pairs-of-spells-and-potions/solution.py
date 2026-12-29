class Solution:
    def successfulPairs(self, spells, potions, success):
        from bisect import bisect_left
        potions.sort()
        return [len(potions)-bisect_left(potions,(success+s-1)//s) for s in spells]
