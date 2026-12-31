class Solution:
    def equal012(self, s):
        seen = {(0,0):1}
        a = b = ans = 0
        for c in s:
            a += (c=='0')-(c=='1')
            b += (c=='0')-(c=='2')
            v = seen.get((a,b),0)
            ans += v
            seen[a,b] = v+1
        return ans
