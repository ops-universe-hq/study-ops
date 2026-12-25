class Solution:
    def validPalindrome(self, s):
        i, j = 0, len(s) - 1
        while i < j and s[i] == s[j]:
            i += 1
            j -= 1
        a, b = s[i+1:j+1], s[i:j]
        return a == a[::-1] or b == b[::-1]
