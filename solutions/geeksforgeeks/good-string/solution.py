class Solution:
    def isGoodString(self, s):
        return all(abs(ord(a)-ord(b)) in (1,25) for a,b in zip(s,s[1:]))
