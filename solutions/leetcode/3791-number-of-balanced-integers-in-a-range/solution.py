class Solution:
    def countBalanced(self,low,high):
        def count(n):
            s=str(n)
            @cache
            def f(i,d,t):
                if i==len(s): return int(d==0)
                m=int(s[i]) if t else 9
                return sum(f(i+1,x-d,t and x==m) for x in range(m+1))
            return f(0,0,True)
        return count(high)-count(low-1)
