class Solution:
    def minimumLength(self, s):
        from collections import Counter
        return sum(1 if n%2 else 2 for n in Counter(s).values())
