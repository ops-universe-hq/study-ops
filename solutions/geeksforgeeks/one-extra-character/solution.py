class Solution:
    def extraChar(self, s1, s2):
        x = 0
        for c in s1+s2:
            x ^= ord(c)
        return chr(x)
