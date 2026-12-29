class Solution:
    def countServers(self,grid):
        rows=list(map(sum,grid))
        cols=list(map(sum,zip(*grid)))
        return sum(x and (rows[i]>1 or cols[j]>1) for i,row in enumerate(grid) for j,x in enumerate(row))
