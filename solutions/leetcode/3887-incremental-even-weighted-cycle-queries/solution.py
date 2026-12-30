class Solution:
    def numberOfEdgesAdded(self,n,edges):
        p=list(range(n))
        val=[0]*n
        size=[1]*n
        def find(x):
            if x!=p[x]:
                y=p[x]
                p[x]=find(y)
                val[x]^=val[y]
            return p[x]
        ans=0
        for u,v,w in edges:
            a,b=find(u),find(v)
            t=val[u]^val[v]^w
            if a==b:
                ans+=int(t==0)
                continue
            if size[a]>size[b]: a,b=b,a
            p[a]=b
            val[a]=t
            size[b]+=size[a]
            ans+=1
        return ans
