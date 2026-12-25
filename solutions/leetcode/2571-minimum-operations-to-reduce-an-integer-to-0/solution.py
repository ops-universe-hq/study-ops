class Solution:
    def minOperations(self, n):
        ans = 0
        while n:
            if n & 1:
                ans += 1
                n += 1 if n & 2 else -1
            n >>= 1
        return ans
