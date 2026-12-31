class Solution:
    def newIPAdd(self, s):
        return '.'.join(x.lstrip('0') or '0' for x in s.split('.'))
