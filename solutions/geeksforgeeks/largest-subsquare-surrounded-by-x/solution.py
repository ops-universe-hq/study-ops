class Solution:
    def largestSubsquare(self, mat):
        n = len(mat)
        up = [[0]*n for _ in mat]
        left = [[0]*n for _ in mat]
        best = 0
        for i,row in enumerate(mat):
            for j,c in enumerate(row):
                if c!='X':
                    continue
                up[i][j] = 1+(up[i-1][j] if i else 0)
                left[i][j] = 1+(left[i][j-1] if j else 0)
                k = min(up[i][j],left[i][j])
                while k>best:
                    if up[i][j-k+1]>=k and left[i-k+1][j]>=k:
                        best = k
                        break
                    k -= 1
        return best
