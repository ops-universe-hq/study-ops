class Solution:
    def generate(self, numRows):
        rows = []
        row = [1]
        for _ in range(numRows):
            rows.append(row)
            row = [a+b for a,b in zip([0]+row,row+[0])]
        return rows
