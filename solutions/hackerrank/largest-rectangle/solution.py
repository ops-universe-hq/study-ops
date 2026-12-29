import sys
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
heights = data[1:1 + n]
stack = []
best = 0
for i in range(n + 1):
    current = heights[i] if i < n else 0
    while stack and heights[stack[-1]] > current:
        height = heights[stack.pop()]
        left = stack[-1] if stack else -1
        best = max(best, height * (i - left - 1))
    stack.append(i)
print(best)
