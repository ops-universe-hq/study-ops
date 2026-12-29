class Solution:
    def shiftDistance(self, s, t, nextCost, previousCost):
        from itertools import accumulate
        forward = list(accumulate(nextCost*2,initial=0))
        back = list(accumulate(previousCost*2,initial=0))
        total = 0
        for x,y in zip(s,t):
            i,j = ord(x)-97,ord(y)-97
            a = forward[j+26*(j<i)]-forward[i]
            b = back[i+1+26*(i<j)]-back[j+1]
            total += min(a,b)
        return total
