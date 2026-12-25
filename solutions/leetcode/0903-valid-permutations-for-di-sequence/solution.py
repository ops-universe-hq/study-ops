class Solution:
    def numPermsDISequence(self, s):
        dp = [1]
        for c in s:
            total = sum(dp)
            prefix = 0
            nxt = []
            for v in dp+[0]:
                val = prefix if c=='I' else total-prefix
                nxt.append(val%1000000007)
                prefix += v
            dp = nxt
        return sum(dp)%1000000007
