class Solution:
    def maxStability(self,n,edges,k):
        p=list(range(n))
        def root(x):
            while p[x]!=x:
                p[x]=p[p[x]]
                x=p[x]
            return x
        def join(u,v):
            a,b=root(u),root(v)
            if a==b: return False
            p[a]=b
            return True
        cap=inf
        count=n-1
        opt=[]
        for u,v,s,must in edges:
            if must:
                if not join(u,v): return -1
                cap=min(cap,s)
                count-=1
            else: opt.append((s,u,v))
        for s,u,v in sorted(opt,reverse=True):
            if join(u,v):
                count-=1
                cap=min(cap,s*2 if count<k else s)
        return cap if count==0 else -1
