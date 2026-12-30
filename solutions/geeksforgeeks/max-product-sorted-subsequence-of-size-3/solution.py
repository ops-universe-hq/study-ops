class Solution:
    def maxProductSubsequence(self, arr):
        from itertools import accumulate
        right = list(accumulate(reversed(arr),max))[::-1]
        seen = best = 0
        ans = []
        for x,z in zip(arr,right):
            bit = 1 << x
            if x < z:
                y = (seen & (bit-1)).bit_length()-1
                if y >= 0 and (not ans or y*x*z > best):
                    best = y*x*z
                    ans = [y,x,z]
            seen |= bit
        return ans
