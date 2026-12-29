class Solution:
    def maxIncreaseKeepingSkyline(self,grid):
        cols=list(map(max,zip(*grid)))
        ans=0
        for row in grid:
            top=max(row)
            ans+=sum(min(top,c)-x for c,x in zip(cols,row))
        return ans
