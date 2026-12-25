class Solution:
    def minimumTotal(self,triangle):
        d=triangle[-1][:]
        for row in reversed(triangle[:-1]):
            for i,v in enumerate(row):
                d[i]=v+min(d[i],d[i+1])
        return d[0]
