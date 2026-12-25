import sys
values = list(map(int, sys.stdin.buffer.read().split()))
n = values[0]
arr = values[1:1 + n]
previous_two = previous_one = 0
for value in arr:
    current = max(previous_one, previous_two + value)
    previous_two, previous_one = previous_one, current
print(previous_one)
