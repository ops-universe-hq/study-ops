class Solution:
    def sameSeq(self, s1, s2):
        from itertools import groupby
        return [c for c,_ in groupby(s1)]==[c for c,_ in groupby(s2)]
