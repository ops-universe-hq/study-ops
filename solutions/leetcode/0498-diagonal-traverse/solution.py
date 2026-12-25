class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        m=len(mat);n=len(mat[0]);out=[]
        for d in range(m+n-1):
            vals=[mat[i][d-i] for i in range(max(0,d-n+1),min(m-1,d)+1)]
            out.extend(vals[::-1] if d%2==0 else vals)
        return out
