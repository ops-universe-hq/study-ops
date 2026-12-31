class Solution:
    def countSubarrays(self, nums):
        from math import gcd
        states = {}
        ans = 0
        for x in nums:
            nxt = {(x,x):1}
            for (a,g),count in states.items():
                key = (a & x,gcd(g,x))
                nxt[key] = nxt.get(key,0)+count
            states = nxt
            ans += sum(c for (a,g),c in states.items() if a==g)
        return ans
