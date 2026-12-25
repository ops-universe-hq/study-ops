class Solution:
    def makeStringSorted(self, s):
        from collections import Counter
        m = 1000000007
        counts = Counter()
        ways = 1
        ans = 0
        for i,c in enumerate(reversed(s),1):
            counts[c] += 1
            smaller = sum(v for x,v in counts.items() if x<c)
            scale = ways*pow(counts[c],-1,m)%m
            ans = (ans+smaller*scale)%m
            ways = scale*i%m
        return ans
