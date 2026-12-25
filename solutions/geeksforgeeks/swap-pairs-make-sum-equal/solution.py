class Solution:
    def findSwapValues(self, a, b):
        difference = sum(a) - sum(b)
        if difference % 2:
            return False
        half = difference // 2
        values = set(b)
        return any(x - half in values for x in a)
