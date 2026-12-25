class Solution:
    def isRationalEqual(self, s, t):
        from fractions import Fraction
        def value(x):
            a,_,b = x.partition('(')
            v = Fraction(a)
            if b:
                digits = b[:-1]
                scale = 10**len(a.partition('.')[2])
                v += Fraction(int(digits),scale*(10**len(digits)-1))
            return v
        return value(s)==value(t)
