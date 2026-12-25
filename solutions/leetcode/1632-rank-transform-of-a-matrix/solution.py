class Solution:
    def matrixRankTransform(self, matrix):
        from collections import defaultdict
        groups = defaultdict(list)
        m,n = len(matrix),len(matrix[0])
        for i,row in enumerate(matrix):
            for j,x in enumerate(row):
                groups[x].append((i,j+m))
        rank = [0]*(m+n)
        for x in sorted(groups):
            p = {}
            def root(i):
                p.setdefault(i,i)
                while i!=p[i]:
                    p[i] = p[p[i]]
                    i = p[i]
                return i
            for i,j in groups[x]:
                p[root(i)] = root(j)
            scores = defaultdict(int)
            for i in p:
                a = root(i)
                scores[a] = max(scores[a],rank[i]+1)
            for i,j in groups[x]:
                matrix[i][j-m] = rank[i] = rank[j] = scores[root(i)]
        return matrix
