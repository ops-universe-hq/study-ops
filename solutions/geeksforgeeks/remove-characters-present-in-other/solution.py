class Solution:
    def removeChars(self, s1, s2):
        return s1.translate(str.maketrans('','',s2))
