class Solution:
    def myPow(self, x: float, n: int) -> float:
        exponent = abs(n)
        result = 1.0
        while exponent:
            if exponent & 1:
                result *= x
            x *= x
            exponent >>= 1
        return result if n >= 0 else 1.0 / result
