class Solution:
    def construct(self,grid):
        def build(i,j,n):
            v=grid[i][j]
            if all(x==v for r in range(i,i+n) for x in grid[r][j:j+n]):
                return Node(bool(v),True,None,None,None,None)
            m=n//2
            a,b=build(i,j,m),build(i,j+m,m)
            c,d=build(i+m,j,m),build(i+m,j+m,m)
            return Node(True,False,a,b,c,d)
        return build(0,0,len(grid))
