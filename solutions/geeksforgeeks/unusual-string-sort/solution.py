class Solution:
    def stringSort(self, s):
        from itertools import zip_longest
        a = sorted(c for c in s if c.isupper())
        b = sorted(c for c in s if c.islower())
        return ''.join(x+y for x,y in zip_longest(a,b,fillvalue=''))
