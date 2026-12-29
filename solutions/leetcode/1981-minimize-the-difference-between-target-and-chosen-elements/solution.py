class Solution:
    def minimizeTheDifference(self, mat, target):
        bits = 1
        for row in mat:
            nxt = 0
            for x in set(row):
                nxt |= bits << x
            bits = nxt
        return min(abs(i-target) for i in range(bits.bit_length()) if bits>>i & 1)
