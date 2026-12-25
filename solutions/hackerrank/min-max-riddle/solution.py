def riddle(arr):
    n = len(arr)
    best = [0] * n
    stack = []
    for i in range(n + 1):
        current = 0 if i == n else arr[i]
        while stack and arr[stack[-1]] >= current:
            idx = stack.pop()
            left = stack[-1] if stack else -1
            length = i - left - 1
            best[length - 1] = max(best[length - 1], arr[idx])
        if i < n:
            stack.append(i)
    for i in range(n - 2, -1, -1):
        best[i] = max(best[i], best[i + 1])
    return best
import os
n = int(input().strip())
arr = list(map(int, input().split()))
with open(os.environ['OUTPUT_PATH'], 'w') as f:
    f.write(' '.join(map(str, riddle(arr))) + '\n')
