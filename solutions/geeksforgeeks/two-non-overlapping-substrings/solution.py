class Solution:
    def overlapPresent(self, s):
        return any(s.find(a)>=0 and s.rfind(a[::-1])>=s.find(a)+2 for a in ('XY','YX'))
