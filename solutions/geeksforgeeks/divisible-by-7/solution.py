class Solution:
    def isdivisible7(self, num):
        r = 0
        for c in num:
            r = (10*r+int(c))%7
        return int(r==0)
