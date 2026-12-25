class Solution:
    def getMaxArea(self, arr):
        stack = []
        best = 0
        for i, height in enumerate(arr + [0]):
            while stack and arr[stack[-1]] > height:
                h = arr[stack.pop()]
                left = stack[-1] if stack else -1
                best = max(best, h * (i - left - 1))
            stack.append(i)
        return best
