class Solution:
    def minChanges(self, s):
        return len(s)-len(set(s)) if len(s)<=26 else -1
