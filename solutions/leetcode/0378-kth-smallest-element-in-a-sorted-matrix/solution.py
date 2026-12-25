class Solution:
    def kthSmallest(self,matrix,k):
        from bisect import bisect_right
        l,r=matrix[0][0],matrix[-1][-1]
        while l<r:
            m=(l+r)//2
            if sum(bisect_right(row,m) for row in matrix)<k: l=m+1
            else: r=m
        return l
