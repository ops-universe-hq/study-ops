class Solution:
    def findSolution(self,customfunction,z):
        i,j=1,1000
        out=[]
        while i<=1000 and j>=1:
            v=customfunction.f(i,j)
            if v==z: out.append([i,j])
            if v<=z: i+=1
            if v>=z: j-=1
        return out
