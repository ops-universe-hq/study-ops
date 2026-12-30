class Solution:
    def countFancy(self,l,r):
        def good(x):
            s=str(x)
            return all(a<b for a,b in pairwise(s)) or all(a>b for a,b in pairwise(s))
        def count(n):
            s=str(n)
            @cache
            def f(i,total,tight):
                if i==len(s): return int(good(total))
                m=int(s[i]) if tight else 9
                return sum(f(i+1,total+x,tight and x==m) for x in range(m+1))
            return f(0,0,True)
        ans=count(r)-count(l-1)
        for size in range(2,11):
            for a in combinations(range(10),size):
                if good(sum(a)): continue
                v=''.join(map(str,a))
                ans+=int(l<=int(v[::-1])<=r)
                if a[0]: ans+=int(l<=int(v)<=r)
        return ans
