class Solution:
    def findGoodStrings(self, n, s1, s2, evil):
        from functools import cache
        @cache
        def step(j,c):
            s = evil[:j]+c
            while not evil.startswith(s):
                s = s[1:]
            return len(s)
        dp = {(0,True,True):1}
        for a,b in zip(s1,s2):
            nxt = {}
            for (j,l,r),v in dp.items():
                for x in range(ord(a) if l else 97,ord(b)+1 if r else 123):
                    c = chr(x)
                    k = step(j,c)
                    if k<len(evil):
                        key = k,l and c==a,r and c==b
                        nxt[key] = (nxt.get(key,0)+v)%1000000007
            dp = nxt
        return sum(dp.values())%1000000007
