class Solution:
    def countCoveredBuildings(self, n, buildings):
        rows = {}
        cols = {}
        for x,y in buildings:
            for d,a,b in ((rows,x,y),(cols,y,x)):
                lo,hi = d.get(a,(b,b))
                d[a] = min(lo,b),max(hi,b)
        return sum(rows[x][0]<y<rows[x][1] and cols[y][0]<x<cols[y][1] for x,y in buildings)
