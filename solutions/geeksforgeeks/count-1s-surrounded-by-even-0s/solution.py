class Solution:
    def countSurroundedOnes(self, matrix):
        ans = 0
        for i,row in enumerate(matrix):
            for j,v in enumerate(row):
                if v:
                    z = sum(r[max(j-1,0):j+2].count(0) for r in matrix[max(i-1,0):i+2])
                    ans += z>0 and z%2==0
        return ans
