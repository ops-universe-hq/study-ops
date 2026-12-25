class Solution:
    def maxSumSubmatrix(self, matrix, k):
        from sortedcontainers import SortedList
        if len(matrix)>len(matrix[0]):
            matrix = list(zip(*matrix))
        best = -float('inf')
        for i in range(len(matrix)):
            sums = [0]*len(matrix[0])
            for row in matrix[i:]:
                seen = SortedList([0])
                prefix = 0
                for j,x in enumerate(row):
                    sums[j] += x
                    prefix += sums[j]
                    idx = seen.bisect_left(prefix-k)
                    if idx<len(seen):
                        best = max(best,prefix-seen[idx])
                        if best == k:
                            return k
                    seen.add(prefix)
        return best
