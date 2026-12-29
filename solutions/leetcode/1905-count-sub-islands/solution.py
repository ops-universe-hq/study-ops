class Solution:
    def countSubIslands(self,grid1,grid2):
        m,n=len(grid1),len(grid1[0])
        ans=0
        for i in range(m):
            for j in range(n):
                if not grid2[i][j]: continue
                stack=[(i,j)]
                ok=1
                while stack:
                    a,b=stack.pop()
                    if 0<=a<m and 0<=b<n and grid2[a][b]:
                        grid2[a][b]=0
                        ok&=grid1[a][b]
                        stack.extend(((a+1,b),(a-1,b),(a,b+1),(a,b-1)))
                ans+=ok
        return ans
