class Solution:
    def minVal(self, a, b):
        k = b.bit_count()
        while a.bit_count() > k:
            a &= a-1
        while a.bit_count() < k:
            a |= a+1
        return a
