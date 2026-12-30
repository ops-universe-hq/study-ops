class Solution:
    def nonRepetitive(self, s):
        from itertools import groupby
        return len(set(s))==sum(1 for _ in groupby(s))
