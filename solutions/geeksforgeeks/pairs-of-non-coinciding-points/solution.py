class Solution:
    def numOfPairs(self, x, y):
        from collections import Counter
        def pairs(a):
            return sum(v*(v-1)//2 for v in Counter(a).values())
        return pairs(x)+pairs(y)-2*pairs(zip(x,y))
