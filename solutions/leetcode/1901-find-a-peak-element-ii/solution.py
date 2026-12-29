class Solution:
    def findPeakGrid(self,mat):
        l,r=0,len(mat)-1
        while l<r:
            m=(l+r)//2
            j=mat[m].index(max(mat[m]))
            if mat[m][j]<mat[m+1][j]: l=m+1
            else: r=m
        return [l,mat[l].index(max(mat[l]))]
