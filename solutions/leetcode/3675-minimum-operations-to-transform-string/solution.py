class Solution:
    def minOperations(self, s: str) -> int:
        ans = 0
        for ch in s:
            d = (ord('a') - ord(ch)) % 26
            if d > ans:
                ans = d
        return ans
