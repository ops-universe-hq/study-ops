from collections import deque
def minimumMoves(grid, startX, startY, goalX, goalY):
    n=len(grid); inf=10**9
    dist=[[inf]*n for _ in range(n)]
    dist[startX][startY]=0; q=deque([(startX,startY)])
    while q:
        r,c=q.popleft()
        if (r,c)==(goalX,goalY): return dist[r][c]
        for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr,nc=r+dr,c+dc
            while 0<=nr<n and 0<=nc<n and grid[nr][nc]=='.':
                if dist[nr][nc] == inf:
                    dist[nr][nc]=dist[r][c]+1
                    q.append((nr,nc))
                nr+=dr; nc+=dc
    return -1
import os
n=int(input().strip()); grid=[input().strip() for _ in range(n)]
sx,sy,gx,gy=map(int,input().split())
with open(os.environ['OUTPUT_PATH'],'w') as f: f.write(str(minimumMoves(grid,sx,sy,gx,gy))+'\n')
