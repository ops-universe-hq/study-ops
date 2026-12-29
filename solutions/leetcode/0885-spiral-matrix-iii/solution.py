class Solution:
    def spiralMatrixIII(self,rows,cols,rStart,cStart):
        i,j=rStart,cStart
        out=[[i,j]]
        step=1
        while len(out)<rows*cols:
            for a,b in ((0,1),(1,0),(0,-1),(-1,0)):
                for _ in range(step):
                    i+=a
                    j+=b
                    if 0<=i<rows and 0<=j<cols: out.append([i,j])
                if a: step+=1
        return out
