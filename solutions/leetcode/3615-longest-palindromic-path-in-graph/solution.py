class Solution:
    def maxLen(self,n,edges,label):
        adj=[0]*n
        same=[0]*n
        for i in range(n):
            for j in range(n):
                if label[i]==label[j]: same[i]|=1<<j
        for i,j in edges:
            adj[i]|=1<<j
            adj[j]|=1<<i
        @cache
        def f(i,j,mask):
            best=mask.bit_count()
            a=adj[i]&~mask
            while a:
                b=a&-a
                a-=b
                u=b.bit_length()-1
                t=adj[j]&same[u]&~(mask|b)
                while t:
                    c=t&-t
                    t-=c
                    v=c.bit_length()-1
                    best=max(best,f(min(u,v),max(u,v),mask|b|c))
            return best
        ans=max(f(i,i,1<<i) for i in range(n))
        for i,j in edges:
            if label[i]==label[j]: ans=max(ans,f(i,j,(1<<i)|(1<<j)))
        return ans
