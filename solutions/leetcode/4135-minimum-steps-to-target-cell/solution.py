class Solution:
    def minStepsToTarget(self, grid, target):
        from collections import deque
        m,n = len(grid),len(grid[0])
        queue = deque([(*target,0)])
        seen = {tuple(target)}
        while queue:
            r,c,d = queue.popleft()
            for bit,x,y in ((1,r-1,c),(2,r,c+1),(4,r+1,c),(8,r,c-1)):
                if not grid[r][c]&bit:
                    continue
                if not (0<=x<m and 0<=y<n):
                    return d+1
                if (x,y) not in seen:
                    seen.add((x,y))
                    queue.append((x,y,d+1))
        return -1
