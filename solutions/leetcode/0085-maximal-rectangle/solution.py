class Solution:
    def maximalRectangle(self, matrix):
        heights = [0]*(len(matrix[0])+1)
        best = 0
        for row in matrix:
            for j, v in enumerate(row):
                heights[j] = heights[j]+1 if v == '1' else 0
            stack = [-1]
            for j,h in enumerate(heights):
                while stack[-1] != -1 and heights[stack[-1]] > h:
                    high = heights[stack.pop()]
                    best = max(best, high*(j-stack[-1]-1))
                stack.append(j)
        return best
