class Solution:
    def almostPalindromic(self, s):
        n = len(s)
        pal = [True]*n
        almost = [True]*n
        best = 1
        for i in range(n-2,-1,-1):
            prev = pal[:]
            for j in range(i+1,n):
                pal[j] = s[i]==s[j] and prev[j-1]
            for j in range(n-1,i,-1):
                almost[j] = prev[j] or pal[j-1] or (s[i]==s[j] and almost[j-1])
                if almost[j]:
                    best = max(best,j-i+1)
        return best
