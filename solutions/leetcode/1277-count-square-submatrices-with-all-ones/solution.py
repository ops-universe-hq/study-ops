class Solution:
    def countSquares(self,matrix):
        ans=0
        for i,row in enumerate(matrix):
            for j,v in enumerate(row):
                if v and i and j:
                    row[j]+=min(row[j-1],matrix[i-1][j],matrix[i-1][j-1])
                ans+=row[j]
        return ans
