class Solution:
    def largestComponentSize(self, nums):
        n=len(nums)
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
        seen={}
        for i,x in enumerate(nums):
            d=2
            while d*d<=x:
                if x%d==0:
                    join(i,seen.setdefault(d,i))
                    while x%d==0: x//=d
                d+=1
            if x>1: join(i,seen.setdefault(x,i))
        return max(size)
