class Solution:
    def findElement(self, mat):
        n = len(mat)
        if n==1:
            return 1
        i = next(i for i,r in enumerate(mat) if 0 in r)
        j = mat[i].index(0)
        target = sum(mat[(i+1)%n])
        x = target-sum(mat[i])
        if x<=0:
            return -1
        mat[i][j] = x
        ok = all(sum(r)==target for r in mat) and all(sum(c)==target for c in zip(*mat))
        ok = ok and sum(mat[t][t] for t in range(n))==sum(mat[t][-t-1] for t in range(n))==target
        mat[i][j] = 0
        return x if ok else -1
