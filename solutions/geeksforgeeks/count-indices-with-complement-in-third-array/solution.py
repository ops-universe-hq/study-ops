class Solution:
    def sumIndexes(self, a, b, c):
        values = set(c)
        return sum(x-y in values for x,y in zip(a,b))
