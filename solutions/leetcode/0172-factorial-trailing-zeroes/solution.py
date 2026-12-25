class Solution:
    def trailingZeroes(self, n):
        total = 0
        while n:
            n //= 5
            total += n
        return total
