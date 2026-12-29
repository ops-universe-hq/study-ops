class Solution:
    def beautifulSubstrings(self, s, k):
        ans = 0
        for i in range(len(s)):
            v = c = 0
            for x in s[i:]:
                if x in 'aeiou':
                    v += 1
                else:
                    c += 1
                if v==c and v*c%k==0:
                    ans += 1
        return ans
