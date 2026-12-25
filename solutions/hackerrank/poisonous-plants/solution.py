import sys
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
plants = data[1:1 + n]
stack = []
answer = 0
for pesticide in plants:
    days = 0
    while stack and stack[-1][0] >= pesticide:
        days = max(days, stack.pop()[1])
    if stack:
        days += 1
    answer = max(answer, days)
    stack.append((pesticide, days))
print(answer)
