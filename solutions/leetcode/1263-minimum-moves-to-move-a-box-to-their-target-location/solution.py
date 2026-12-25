class Solution:
    def minPushBox(self, grid):
        from collections import deque
        m,n = len(grid),len(grid[0])
        cells = set()
        for i,row in enumerate(grid):
            for j,c in enumerate(row):
                p = complex(i,j)
                if c!='#':
                    cells.add(p)
                if c=='B':
                    box = p
                if c=='T':
                    goal = p
                if c=='S':
                    start = p
        q = deque([(box,start,0)])
        seen = set()
        while q:
            b,s,cost = q.popleft()
            if b==goal:
                return cost
            if (b,s) in seen:
                continue
            seen.add((b,s))
            for d in (1,-1,1j,-1j):
                if s+d==b:
                    if b+d in cells:
                        q.append((b+d,b,cost+1))
                elif s+d in cells:
                    q.appendleft((b,s+d,cost))
        return -1
