class Solution:
    def kroneckerProduct(self, a, b):
        return [[x*y for x in r for y in t] for r in a for t in b]
