class Solution:
    def removeDuplicates(self, s):
        from itertools import groupby
        return ''.join(k for k,_ in groupby(s))
