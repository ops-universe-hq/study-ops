class Solution:
    def countDistinct(self, s):
        return len(set(zip(s,s[1:])))
