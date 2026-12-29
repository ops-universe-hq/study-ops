class Solution:
    def maxProductPath(self,grid):
        d=[None]*len(grid[0])
        for i,row in enumerate(grid):
            for j,x in enumerate(row):
                prev=[]
                if i: prev.extend(d[j])
                if j: prev.extend(d[j-1])
                a=[x*y for y in prev] or [x]
                d[j]=(min(a),max(a))
        best=d[-1][1]
        return -1 if best<0 else best%1000000007
