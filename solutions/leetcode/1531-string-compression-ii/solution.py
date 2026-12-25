class Solution:
    def getLengthOfOptimalCompression(self, s, k):
        from functools import cache
        n = len(s)
        @cache
        def dp(i,left):
            if n-i<=left:
                return 0
            best = dp(i+1,left-1) if left else n
            matches = removed = 0
            for j in range(i,n):
                if s[j]==s[i]:
                    matches += 1
                else:
                    removed += 1
                    if removed>left:
                        break
                    continue
                size = 1 if matches==1 else 1+len(str(matches))
                best = min(best,size+dp(j+1,left-removed))
            return best
        return dp(0,k)
