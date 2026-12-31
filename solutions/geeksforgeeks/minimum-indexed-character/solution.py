class Solution:
    def minIndexChar(self, s1, s2):
        chars = set(s2)
        return next((i for i,c in enumerate(s1) if c in chars),-1)
