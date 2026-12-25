class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        n=len(grid);areas={};ident=2
        for r in range(n):
            for c in range(n):
                if grid[r][c]!=1:continue
                stack=[(r,c)];grid[r][c]=ident;area=0
                while stack:
                    x,y=stack.pop();area+=1
                    for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                        if 0<=a<n and 0<=b<n and grid[a][b]==1:grid[a][b]=ident;stack.append((a,b))
                areas[ident]=area;ident+=1
        best=max(areas.values(),default=0)
        for r in range(n):
            for c in range(n):
                if grid[r][c]==0:
                    ids={grid[a][b] for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)) if 0<=a<n and 0<=b<n}
                    best=max(best,1+sum(areas.get(x,0) for x in ids))
        return best or n*n
