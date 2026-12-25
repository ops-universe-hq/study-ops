class Solution:
    def posOfRightMostDiffBit(self, m, n):
        xor_val = m ^ n
        if xor_val == 0:
            return -1
        return (xor_val & -xor_val).bit_length()
