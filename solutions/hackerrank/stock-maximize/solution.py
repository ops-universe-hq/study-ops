import sys
data = list(map(int, sys.stdin.buffer.read().split()))
t = data[0]
idx = 1
answers = []
for _ in range(t):
    n = data[idx]
    idx += 1
    prices = data[idx:idx + n]
    idx += n
    best = profit = 0
    for price in reversed(prices):
        if price > best:
            best = price
        else:
            profit += best - price
    answers.append(str(profit))
print('\n'.join(answers))
