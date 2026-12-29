class Solution:
    def checkStrings(self, s1, s2):
        return all(sorted(s1[i::2])==sorted(s2[i::2]) for i in range(2))
