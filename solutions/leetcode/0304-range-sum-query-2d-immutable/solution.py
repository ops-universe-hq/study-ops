class NumMatrix:
    def __init__(self,matrix):
        self.p=[[0]*(len(matrix[0])+1)]
        for row in matrix:
            r=[0]
            total=0
            for j,x in enumerate(row,1):
                total+=x
                r.append(total+self.p[-1][j])
            self.p.append(r)
    def sumRegion(self,row1,col1,row2,col2):
        p=self.p
        return p[row2+1][col2+1]-p[row1][col2+1]-p[row2+1][col1]+p[row1][col1]
