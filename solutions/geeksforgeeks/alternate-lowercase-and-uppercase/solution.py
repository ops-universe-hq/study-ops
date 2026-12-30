class Solution:
    def altCase(self, s):
        upper = s[0].isupper()
        return ''.join(c.upper() if upper ^ (i%2) else c.lower() for i,c in enumerate(s))
