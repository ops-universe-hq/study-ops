class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        MIN_INT, MAX_INT = -(1 << 31), (1 << 31) - 1
        if dividend == MIN_INT and divisor == -1:
            return MAX_INT

        negative = (dividend < 0) != (divisor < 0)
        remaining, unit = abs(dividend), abs(divisor)
        quotient = 0
        while remaining >= unit:
            chunk, multiple = unit, 1
            while remaining >= (chunk << 1):
                chunk <<= 1
                multiple <<= 1
            remaining -= chunk
            quotient += multiple
        return -quotient if negative else quotient
