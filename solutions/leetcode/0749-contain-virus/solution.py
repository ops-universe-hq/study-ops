class Solution:
    def containVirus(self, isInfected):
        g = isInfected
        m,n = len(g),len(g[0])
        ans = 0
        while True:
            seen = set()
            regions = []
            for i in range(m):
                for j in range(n):
                    if g[i][j]!=1 or (i,j) in seen:
                        continue
                    cells = [(i,j)]
                    seen.add((i,j))
                    border = set()
                    walls = 0
                    for a,b in cells:
                        for x,y in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                            if not (0<=x<m and 0<=y<n):
                                continue
                            if g[x][y]==0:
                                border.add((x,y))
                                walls += 1
                            elif g[x][y]==1 and (x,y) not in seen:
                                seen.add((x,y))
                                cells.append((x,y))
                    if border:
                        regions.append((cells,border,walls))
            if not regions:
                return ans
            regions.sort(key=lambda z:len(z[1]))
            cells,_,walls = regions.pop()
            ans += walls
            for x,y in cells:
                g[x][y] = -1
            for _,border,_ in regions:
                for x,y in border:
                    g[x][y] = 1
