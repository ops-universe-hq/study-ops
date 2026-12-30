class Solution:
    def countGoodIntegersOnPath(self,l,r,directions):
        path=set(accumulate((4 if c=='D' else 1 for c in directions),initial=0))
        def count(n):
            s=str(n).zfill(16)
            @cache
            def f(i,last,tight):
                if i==16: return 1
                m=int(s[i]) if tight else 9
                if i in path:
                    return sum(f(i+1,x,tight and x==m) for x in range(last,m+1))
                return m*f(i+1,last,False)+f(i+1,last,tight)
            return f(0,0,True)
        return count(r)-count(l-1)
