class Solution:
    def reverses(self, s):
        a = iter(s.replace(' ','')[::-1])
        return ''.join(c if c==' ' else next(a) for c in s)
