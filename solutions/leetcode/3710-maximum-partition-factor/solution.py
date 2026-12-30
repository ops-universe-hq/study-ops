class Solution:
    def maxPartitionFactor(self,points):
        n=len(points)
        if n==2: return 0
        p=list(range(2*n))
        def root(x):
            while p[x]!=x:
                p[x]=p[p[x]]
                x=p[x]
            return x
        edges=[]
        for i,(x,y) in enumerate(points):
            for j in range(i):
                a,b=points[j]
                edges.append((abs(x-a)+abs(y-b),i,j))
        for d,i,j in sorted(edges):
            if root(i)==root(j): return d
            p[root(i)]=root(j+n)
            p[root(j)]=root(i+n)
        return 0
