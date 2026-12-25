class Solution:
    def maxRectSum(self, mat):
        rows, cols = len(mat), len(mat[0])
        if rows < cols:
            mat = [list(row) for row in zip(*mat)]
            rows, cols = cols, rows

        answer = -10**30
        for left in range(cols):
            sums = [0] * rows
            for right in range(left, cols):
                for r in range(rows):
                    sums[r] += mat[r][right]
                current = best = sums[0]
                for value in sums[1:]:
                    current = max(value, current + value)
                    best = max(best, current)
                answer = max(answer, best)
        return answer
