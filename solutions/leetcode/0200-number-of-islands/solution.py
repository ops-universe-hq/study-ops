class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:return 0
        m,n=len(grid),len(grid[0]); ans=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]=='1':
                    ans+=1; stack=[(i,j)]; grid[i][j]='0'
                    while stack:
                        r,c=stack.pop()
                        for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
                            if 0<=a<m and 0<=b<n and grid[a][b]=='1':grid[a][b]='0'; stack.append((a,b))
        return ans
