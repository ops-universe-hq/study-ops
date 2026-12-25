class Solution:
    def highestPeak(self, isWater):
        from collections import deque
        m,n=len(isWater),len(isWater[0])
        h=[[-1]*n for _ in range(m)]
        q=deque()
        for i in range(m):
            for j in range(n):
                if isWater[i][j]:
                    q.append((i,j))
                    h[i][j]=0
        while q:
            i,j=q.popleft()
            for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<=x<m and 0<=y<n and h[x][y]<0:
                    h[x][y]=h[i][j]+1
                    q.append((x,y))
        return h
