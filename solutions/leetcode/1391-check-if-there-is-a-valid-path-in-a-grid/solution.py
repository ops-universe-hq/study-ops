class Solution:
    def hasValidPath(self,grid):
        m,n=len(grid),len(grid[0])
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        roads=[(),(0,2),(1,3),(1,2),(0,1),(2,3),(0,3)]
        stack=[(0,0)]
        seen={(0,0)}
        while stack:
            i,j=stack.pop()
            if (i,j)==(m-1,n-1): return True
            for d in roads[grid[i][j]]:
                a,b=dirs[d]
                x,y=i+a,j+b
                if 0<=x<m and 0<=y<n and (x,y) not in seen:
                    if (d+2)%4 in roads[grid[x][y]]:
                        seen.add((x,y))
                        stack.append((x,y))
        return False
