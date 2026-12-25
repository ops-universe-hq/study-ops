import sys
values = list(map(int, sys.stdin.buffer.read().split()))
n = values[0]
energy = 0
for height in reversed(values[1:n + 1]):
    energy = (energy + height + 1) // 2
print(energy)
