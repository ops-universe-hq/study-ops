class Solution:
    def printVertically(self,s):
        from itertools import zip_longest
        return [''.join(row).rstrip() for row in zip_longest(*s.split(),fillvalue=' ')]
