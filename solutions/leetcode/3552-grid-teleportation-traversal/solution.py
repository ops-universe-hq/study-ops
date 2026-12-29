class Solution:
    def minMoves(self, matrix):
        from collections import defaultdict,deque
        m,n = len(matrix),len(matrix[0])
        portals = defaultdict(list)
        for i,row in enumerate(matrix):
            for j,c in enumerate(row):
                if c.isalpha():
                    portals[c].append((i,j))
        dist = [[m*n+1]*n for _ in matrix]
        dist[0][0] = 0
        queue = deque([(0,0)])
        while queue:
            r,c = queue.popleft()
            d = dist[r][c]
            if (r,c)==(m-1,n-1):
                return d
            for a,b in portals.pop(matrix[r][c],()):
                if d<dist[a][b]:
                    dist[a][b] = d
                    queue.appendleft((a,b))
            for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
                if 0<=a<m and 0<=b<n and matrix[a][b]!='#' and d+1<dist[a][b]:
                    dist[a][b] = d+1
                    queue.append((a,b))
        return -1
