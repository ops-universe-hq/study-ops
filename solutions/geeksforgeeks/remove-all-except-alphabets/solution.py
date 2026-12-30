class Solution:
    def removeChars(self, s):
        return ''.join(c for c in s if c.isascii() and c.isalpha())
