class Solution:
    def computeBeforeMatrix(self,after):
        for i in reversed(range(len(after))):
            for j in reversed(range(len(after[i]))):
                if i: after[i][j]-=after[i-1][j]
                if j: after[i][j]-=after[i][j-1]
                if i and j: after[i][j]+=after[i-1][j-1]
        return after
