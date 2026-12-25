class Solution:
    def longestPalindrome(self, s):
        from collections import Counter
        odd = sum(v%2 for v in Counter(s).values())
        return len(s)-max(0,odd-1)
