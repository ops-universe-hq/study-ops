class Solution:
    def minFlips(self, mat):
        m,n = len(mat),len(mat[0])
        start = 0
        moves = []
        for i in range(m):
            for j in range(n):
                start |= mat[i][j]<<(i*n+j)
                mask = 0
                for x,y in ((i,j),(i+1,j),(i-1,j),(i,j-1),(i,j+1)):
                    if 0<=x<m and 0<=y<n:
                        mask |= 1<<(x*n+y)
                moves.append(mask)
        q = [(start,0)]
        seen = {start}
        for a,d in q:
            if not a:
                return d
            for b in moves:
                if a^b not in seen:
                    seen.add(a^b)
                    q.append((a^b,d+1))
        return -1
