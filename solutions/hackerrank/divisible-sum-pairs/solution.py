import os
import sys


def divisible_sum_pairs(values, divisor):
    counts = {}
    pairs = 0
    for value in values:
        remainder = value % divisor
        pairs += counts.get((-remainder) % divisor, 0)
        counts[remainder] = counts.get(remainder, 0) + 1
    return pairs


if __name__ == '__main__':
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    count, divisor = next(tokens), next(tokens)
    values = [next(tokens) for _ in range(count)]
    with open(os.environ['OUTPUT_PATH'], 'w') as output:
        print(divisible_sum_pairs(values, divisor), file=output)
