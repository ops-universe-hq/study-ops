class Solution:
    def minFlips(self, s):
        k = sum(c!='01'[i%2] for i,c in enumerate(s))
        return min(k,len(s)-k)
