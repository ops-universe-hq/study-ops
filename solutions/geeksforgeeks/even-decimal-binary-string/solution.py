class Solution:
    def evenSubStr(self, s):
        return sum(len(s)-i for i,c in enumerate(s) if c=='0')
