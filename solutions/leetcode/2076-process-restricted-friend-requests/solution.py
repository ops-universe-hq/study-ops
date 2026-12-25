class Solution:
    def friendRequests(self, n, restrictions, requests):
        p=list(range(n))
        size=[1]*n
        def root(x):
            while p[x]!=x:
                p[x]=p[p[x]]
                x=p[x]
            return x
        def join(a,b):
            a,b=root(a),root(b)
            if a==b: return
            if size[a]<size[b]: a,b=b,a
            p[b]=a
            size[a]+=size[b]
        ans=[]
        for u,v in requests:
            a,b=root(u),root(v)
            ok=a==b or all({root(x),root(y)}!={a,b} for x,y in restrictions)
            if ok: join(a,b)
            ans.append(ok)
        return ans
