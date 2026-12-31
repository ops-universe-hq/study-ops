class Solution:
    def isIsogram(self, s):
        return len(set(s))==len(s)
