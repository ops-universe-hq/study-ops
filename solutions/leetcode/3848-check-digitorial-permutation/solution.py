class Solution:
    def isDigitorialPermutation(self, n):
        from math import factorial
        digits = str(n)
        value = sum(factorial(int(c)) for c in digits)
        return sorted(str(value))==sorted(digits)
