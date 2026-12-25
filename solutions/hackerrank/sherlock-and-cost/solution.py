import sys

def cost(values):
    low = high = 0
    for previous, current in zip(values, values[1:]):
        next_low = max(low, high + previous - 1)
        next_high = max(low + current - 1, high + abs(current - previous))
        low, high = next_low, next_high
    return max(low, high)

data = list(map(int, sys.stdin.buffer.read().split()))
t = data[0]
index = 1
answers = []
for _ in range(t):
    n = data[index]
    index += 1
    values = data[index:index + n]
    index += n
    answers.append(str(cost(values)))
print('\n'.join(answers))
