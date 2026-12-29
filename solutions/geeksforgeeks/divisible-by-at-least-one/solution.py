class Solution:
    def countMultiples(self, arr, k):
        seen = bytearray(k+1)
        for x in set(arr):
            seen[x::x] = bytes([1])*(k//x)
        return sum(seen)
