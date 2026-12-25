class Solution:
    def uniqueLetterString(self, s):
        last = {}
        total = curr = 0
        for i,c in enumerate(s):
            a,b = last.get(c,(-1,-1))
            curr += i-2*b+a
            total += curr
            last[c] = b,i
        return total
