class Solution:
    def canFormPalindrome(self, s):
        from collections import Counter
        return sum(v%2 for v in Counter(s).values())<=1
