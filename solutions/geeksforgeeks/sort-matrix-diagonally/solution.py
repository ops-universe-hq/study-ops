class Solution:
    def diagonalSort(self, mat):
        from collections import defaultdict
        d = defaultdict(list)
        for i,row in enumerate(mat):
            for j,v in enumerate(row):
                d[i-j].append(v)
        for k in d:
            d[k].sort(reverse=k>0)
        for i,row in enumerate(mat):
            for j in range(len(row)):
                if i!=j:
                    row[j] = d[i-j].pop()
        return mat
