class Solution:
    def nextBeautifulNumber(self, n):
        from itertools import permutations
        limit = len(str(n))+1
        best = 10**limit
        def build(d, digits):
            nonlocal best
            if len(digits) >= len(str(n)):
                for p in set(permutations(digits)):
                    val = int(''.join(p))
                    if n < val < best:
                        best = val
            for x in range(d, min(9,limit-len(digits))+1):
                build(x+1, digits + str(x)*x)
        build(1,'')
        return best
