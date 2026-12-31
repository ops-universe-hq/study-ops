class Solution:
    def maxSum(self, s, a, b):
        weights = dict(zip(a,b))
        start = total = 0
        best = -1001
        for i,c in enumerate(s):
            if total<0:
                total,start = 0,i
            total += weights.get(c,ord(c))
            if total>best:
                best = total
                l,r = start,i+1
        return s[l:r]
