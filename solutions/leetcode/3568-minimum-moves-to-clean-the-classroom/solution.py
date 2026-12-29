class Solution:
    def minMoves(self, classroom, energy):
        from collections import deque
        m,n = len(classroom),len(classroom[0])
        litter = {}
        for i,row in enumerate(classroom):
            for j,c in enumerate(row):
                if c=='S':
                    start = i,j
                if c=='L':
                    litter[i,j] = 1<<len(litter)
        full = (1<<len(litter))-1
        queue = deque([(*start,energy,0,0)])
        best = {}
        while queue:
            r,c,e,mask,d = queue.popleft()
            if mask==full:
                return d
            if not e or best.get((r,c,mask),-1)>=e:
                continue
            best[r,c,mask] = e
            for a,b in ((r+1,c),(r-1,c),(r,c-1),(r,c+1)):
                if 0<=a<m and 0<=b<n and classroom[a][b]!='X':
                    left = energy if classroom[a][b]=='R' else e-1
                    new = mask|litter.get((a,b),0)
                    if left>best.get((a,b,new),-1):
                        queue.append((a,b,left,new,d+1))
        return -1
