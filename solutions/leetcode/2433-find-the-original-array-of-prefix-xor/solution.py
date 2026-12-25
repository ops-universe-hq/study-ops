class Solution:
    def findArray(self, pref):
        return [pref[0]] + [a ^ b for a,b in zip(pref,pref[1:])]
