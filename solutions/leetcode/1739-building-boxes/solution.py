class Solution:
    def minimumBoxes(self, n):
        h = base = 0
        while n>=base+h+1:
            h += 1
            base += h
            n -= base
        extra = 0
        while n>0:
            extra += 1
            n -= extra
        return base+extra
