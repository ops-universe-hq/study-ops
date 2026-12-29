class Solution:
    def minimumBeautifulSubstrings(self, s):
        powers = set()
        x = 1
        while x.bit_length()<=len(s):
            powers.add(bin(x)[2:])
            x *= 5
        dp = [0]+[float('inf')]*len(s)
        for j in range(1,len(s)+1):
            for i in range(j):
                if s[i:j] in powers:
                    dp[j] = min(dp[j],dp[i]+1)
        return dp[-1] if dp[-1]<=len(s) else -1
