class Solution:
    def searchWord(self, mat, word):
        n,m = len(mat),len(mat[0])
        def ok(i,j):
            for x in (-1,0,1):
                for y in (-1,0,1):
                    if not (x or y):
                        continue
                    if all(0<=i+x*k<n and 0<=j+y*k<m and mat[i+x*k][j+y*k]==c for k,c in enumerate(word)):
                        return True
        return [[i,j] for i in range(n) for j in range(m) if mat[i][j]==word[0] and ok(i,j)]
