class Solution:
    def generateStrings(self, s):
        from itertools import product
        return [''.join(t) for t in product(*('01' if c=='?' else c for c in s))]
