class Solution:
    def countEvenSubstr(self, s):
        return sum(i for i,c in enumerate(s,1) if c in '02468')
