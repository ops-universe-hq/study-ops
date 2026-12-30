class Solution:
    def isEven(self, s):
        a,_,b = s.partition('.')
        return (b.rstrip('0') or a)[-1] in '02468'
