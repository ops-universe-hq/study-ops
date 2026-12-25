class Solution:
    def kSimilarity(self, s1, s2):
        from functools import cache
        @cache
        def dp(s):
            if s==s2:
                return 0
            i = next(j for j,c in enumerate(s) if c!=s2[j])
            best = len(s)
            for j in range(i+1,len(s)):
                if s[j]==s2[i] and s[j]!=s2[j]:
                    t = s[:i]+s[j]+s[i+1:j]+s[i]+s[j+1:]
                    best = min(best,1+dp(t))
                    if s[i]==s2[j]:
                        break
            return best
        return dp(s1)
