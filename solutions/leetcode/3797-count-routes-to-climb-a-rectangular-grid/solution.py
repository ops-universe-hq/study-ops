class Solution:
    def numberOfRoutes(self,grid,d):
        mod=1000000007
        m=len(grid[0])
        def step(a,r,row):
            p=list(accumulate(a,initial=0))
            return [(p[min(m,i+r+1)]-p[max(0,i-r)])%mod if c=='.' else 0 for i,c in enumerate(row)]
        dp=None
        for row in reversed(grid):
            a=step(dp,d-1,row) if dp!=None else [int(x=='.') for x in row]
            dp=step(a,d,row)
        return sum(dp)%mod
