class Solution:
    def minimumExchange(self, mat):
        a = [0,0]
        for i,row in enumerate(mat):
            for j,c in enumerate(row):
                a[(i+j)%2] += c=='A'
        n = len(mat)*len(mat[0])
        return min(a[1-i] for i in (0,1) if sum(a)==(n+1-i)//2)
