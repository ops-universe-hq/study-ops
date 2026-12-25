import os
import sys


def breaking_records(scores):
    low = high = scores[0]
    high_breaks = low_breaks = 0
    for score in scores[1:]:
        if score > high:
            high = score
            high_breaks += 1
        elif score < low:
            low = score
            low_breaks += 1
    return high_breaks, low_breaks


if __name__ == '__main__':
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    count = next(tokens)
    scores = [next(tokens) for _ in range(count)]
    high, low = breaking_records(scores)
    with open(os.environ['OUTPUT_PATH'], 'w') as output:
        print(high, low, file=output)
