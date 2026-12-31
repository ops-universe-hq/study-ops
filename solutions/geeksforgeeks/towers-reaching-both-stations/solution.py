class Solution:
    def countCoordinates(self, mat):
        n,m = len(mat),len(mat[0])
        def reach(r,c):
            seen = {(r,j) for j in range(m)} | {(i,c) for i in range(n)}
            stack = list(seen)
            while stack:
                i,j = stack.pop()
                for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                    if 0<=a<n and 0<=b<m and (a,b) not in seen and mat[a][b]>=mat[i][j]:
                        seen.add((a,b))
                        stack.append((a,b))
            return seen
        return len(reach(0,0)&reach(n-1,m-1))
