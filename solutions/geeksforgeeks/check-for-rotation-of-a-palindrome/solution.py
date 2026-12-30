class Solution:
    def isRotatedPalindrome(self, s):
        t = s+s
        for i in range(len(s)):
            a = t[i:i+len(s)]
            if a==a[::-1]:
                return True
        return False
