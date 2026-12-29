class Solution:
    def countPairs(self, a, b, x):
        values = set(b)
        return sum(x-v in values for v in a)
