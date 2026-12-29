class Solution:
    def containsCycle(self,grid):
        m,n=len(grid),len(grid[0])
        seen=set()
        for i in range(m):
            for j in range(n):
                if (i,j) in seen: continue
                stack=[(i,j,-1,-1)]
                seen.add((i,j))
                while stack:
                    x,y,p,q=stack.pop()
                    for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                        if not (0<=a<m and 0<=b<n): continue
                        if (a,b)==(p,q) or grid[a][b]!=grid[x][y]: continue
                        if (a,b) in seen: return True
                        seen.add((a,b))
                        stack.append((a,b,x,y))
        return False
