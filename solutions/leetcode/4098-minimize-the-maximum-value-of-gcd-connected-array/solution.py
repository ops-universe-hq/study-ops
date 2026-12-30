class Solution:
    def minimumMaxValue(self, n, index, value):
        from math import isqrt
        if value == 1:
            return -1
        p = next((d for d in range(2,isqrt(value)+1) if value%d == 0),value)
        if index and value-p < 2*index:
            return -1
        right = n-index-1
        return value if not right else value+p+2*(right-1)
