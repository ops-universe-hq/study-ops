import sys

def min_swaps(arr, target):
    current = arr[:]
    position = {value: i for i, value in enumerate(current)}
    swaps = 0
    for i, wanted in enumerate(target):
        if current[i] != wanted:
            j = position[wanted]
            displaced = current[i]
            current[i], current[j] = current[j], current[i]
            position[displaced] = j
            position[wanted] = i
            swaps += 1
    return swaps

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
arr = data[1:1 + n]
ascending = sorted(arr)
print(min(min_swaps(arr, ascending), min_swaps(arr, ascending[::-1])))
