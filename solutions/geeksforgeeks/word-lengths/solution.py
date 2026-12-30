class Solution:
    def wordLengths(self, s):
        return list(map(len,s.split()))
