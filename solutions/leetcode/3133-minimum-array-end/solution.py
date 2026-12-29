class Solution:
    def minEnd(self, n, x):
        n -= 1
        bit = 1
        while n:
            if not x&bit:
                if n&1:
                    x |= bit
                n >>= 1
            bit <<= 1
        return x
