def twoPluses(grid):
    n, m = len(grid), len(grid[0])
    pluses = []
    for r in range(n):
        for c in range(m):
            if grid[r][c] != 'G': continue
            arm = 0
            while r-arm >= 0 and r+arm < n and c-arm >= 0 and c+arm < m and all(grid[x][y] == 'G' for x,y in ((r-arm,c),(r+arm,c),(r,c-arm),(r,c+arm))):
                cells = {(r+d,c) for d in range(-arm,arm+1)} | {(r,c+d) for d in range(-arm,arm+1)}
                pluses.append((len(cells), cells))
                arm += 1
    pluses.sort(key=lambda p:p[0], reverse=True)
    best = 0
    for i,(a,ca) in enumerate(pluses):
        if a * pluses[0][0] <= best: break
        for b,cb in pluses[i+1:]:
            if a*b <= best: break
            if ca.isdisjoint(cb): best = a*b
    return best
import os
n,m=map(int,input().split())
grid=[input().strip() for _ in range(n)]
with open(os.environ['OUTPUT_PATH'],'w') as f: f.write(str(twoPluses(grid))+'\n')
