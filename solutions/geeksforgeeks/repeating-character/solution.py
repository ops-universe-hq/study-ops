class Solution:
    def repeatedCharacter(self, s):
        from collections import Counter
        counts = Counter(s)
        return next((i for i,c in enumerate(s) if counts[c]>1),-1)
