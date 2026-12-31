class Solution:
    def matrixSum(*args):
        mat,queries = args[-2:]
        n,m = len(mat),len(mat[0])
        offsets = {k:[(a,b) for a in range(-k,k+1) for b in range(-k,k+1) if max(abs(a),abs(b))==k] for k in (1,2)}
        return [sum(mat[i+a][j+b] for a,b in offsets[k] if 0<=i+a<n and 0<=j+b<m) for k,i,j in queries]
