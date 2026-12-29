import sys

def arrayManipulation(n, queries):
    diff = [0] * (n + 2)
    for left, right, value in queries:
        diff[left] += value
        diff[right + 1] -= value
    best = current = 0
    for value in diff[1:n + 1]:
        current += value
        best = max(best, current)
    return best

data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
queries = [data[i:i + 3] for i in range(2, len(data), 3)]
print(arrayManipulation(n, queries))
