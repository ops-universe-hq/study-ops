class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        if not matrix: return 0
        heights = [0] * len(matrix[0])
        best = 0
        for row in matrix:
            for i, cell in enumerate(row):
                heights[i] = heights[i] + 1 if cell == "1" else 0
            stack = []
            for i in range(len(heights) + 1):
                h = heights[i] if i < len(heights) else 0
                while stack and heights[stack[-1]] > h:
                    height = heights[stack.pop()]
                    left = stack[-1] if stack else -1
                    best = max(best, height * (i-left-1))
                stack.append(i)
        return best
