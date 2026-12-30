class Solution:
    def lexicographicallySmallestString(self,s):
        n=len(s)
        @cache
        def f(i,j):
            if i>=j: return ''
            best=s[i]+f(i+1,j)
            for t in range(i+1,j,2):
                if abs(ord(s[i])-ord(s[t])) in (1,25) and not f(i+1,t):
                    best=min(best,f(t+1,j))
            return best
        return f(0,n)
