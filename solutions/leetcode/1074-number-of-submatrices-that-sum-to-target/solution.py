class Solution:
    def numSubmatrixSumTarget(self, matrix, target):
        from collections import Counter
        if len(matrix)>len(matrix[0]):
            matrix = list(zip(*matrix))
        ans = 0
        for i in range(len(matrix)):
            sums = [0]*len(matrix[0])
            for row in matrix[i:]:
                counts = Counter({0:1})
                s = 0
                for j,x in enumerate(row):
                    sums[j] += x
                    s += sums[j]
                    ans += counts[s-target]
                    counts[s] += 1
        return ans
