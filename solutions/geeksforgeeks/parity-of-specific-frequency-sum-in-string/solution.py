class Solution:
    def isEven(self, s):
        from collections import Counter
        return sum(ord(c)%2==v%2 for c,v in Counter(s).items())%2==0
