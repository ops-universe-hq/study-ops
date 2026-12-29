class Solution:
    def canReachCorner(self, xCorner, yCorner, circles):
        X,Y = xCorner,yCorner
        n = len(circles)
        p = list(range(n+2))
        def root(i):
            while p[i]!=i:
                p[i] = p[p[i]]
                i = p[i]
            return i
        def join(i,j):
            p[root(i)] = root(j)
        for i,(x,y,r) in enumerate(circles):
            if x*x+y*y<=r*r or (X-x)**2+(Y-y)**2<=r*r:
                return False
            if x<=r and y<=Y or abs(y-Y)<=r and x<=X:
                join(i,n)
            if y<=r and x<=X or abs(x-X)<=r and y<=Y:
                join(i,n+1)
            for j in range(i):
                a,b,s = circles[j]
                if (x-a)**2+(y-b)**2<=(r+s)**2:
                    if x*s+a*r<X*(r+s) and y*s+b*r<Y*(r+s):
                        join(i,j)
        return root(n)!=root(n+1)
