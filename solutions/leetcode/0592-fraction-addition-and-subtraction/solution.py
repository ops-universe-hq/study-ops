class Solution:
    def fractionAddition(self,expression):
        from fractions import Fraction
        terms=expression.replace('-','+-').split('+')
        x=sum(Fraction(s) for s in terms if s)
        return f'{x.numerator}/{x.denominator}'
