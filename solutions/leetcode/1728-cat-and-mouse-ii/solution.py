class Solution:
    def canMouseWin(self, grid, catJump, mouseJump):
        from collections import deque
        cells = {(i,j):c for i,row in enumerate(grid) for j,c in enumerate(row) if c!='#'}
        start = {c:p for p,c in cells.items()}
        f = start['F']
        def moves(k):
            g = {}
            for i,j in cells:
                a = [(i,j)]
                for x,y in ((0,1),(0,-1),(1,0),(-1,0)):
                    for t in range(1,k+1):
                        p = (i+x*t,j+y*t)
                        if p not in cells:
                            break
                        a.append(p)
                g[i,j] = a
            return g
        mg,cg = moves(mouseJump),moves(catJump)
        q = deque((f,c,1,0) for c in cells if c!=f)
        win = {(f,c,1) for c in cells if c!=f}
        left = {}
        while q:
            m,c,turn,d = q.popleft()
            if (m,c,turn)==(start['M'],start['C'],0):
                return d<=1000
            if turn:
                for x in mg[m]:
                    s = (x,c,0)
                    if x!=c and x!=f and s not in win:
                        win.add(s)
                        q.append((*s,d+1))
            else:
                for y in cg[c]:
                    s = (m,y,1)
                    if y in (f,m) or s in win:
                        continue
                    left[s] = left.get(s,len(cg[y]))-1
                    if not left[s]:
                        win.add(s)
                        q.append((*s,d+1))
        return False
