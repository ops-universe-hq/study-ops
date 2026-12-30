class Solution:
    def divisibleGame(self, nums):
        best, divisor = -1, 2
        state = {}
        prefix = 0
        for x in nums:
            v = x
            p = 2
            factors = []
            while p*p <= v:
                if v%p == 0:
                    factors.append(p)
                    while v%p == 0:
                        v //= p
                p += 1
            if v > 1:
                factors.append(v)
            for p in factors:
                score = x+max(0,state.get(p,0)-prefix)
                state[p] = score+prefix+x
                if score > best or (score == best and p < divisor):
                    best, divisor = score,p
            prefix += x
        return best*divisor % 1000000007
