class Solution:
    def countSubstring(self, s):
        from collections import Counter
        return sum(v*(v+1)//2 for v in Counter(s).values())
