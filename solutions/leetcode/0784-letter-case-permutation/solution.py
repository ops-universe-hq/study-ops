class Solution:
    def letterCasePermutation(self,s):
        out=['']
        for c in s:
            options=[c,c.swapcase()] if c.isalpha() else [c]
            out=[p+x for p in out for x in options]
        return out
