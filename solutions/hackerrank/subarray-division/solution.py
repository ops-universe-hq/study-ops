import os
import sys


def birthday(values, target, length):
    if length > len(values):
        return 0
    window = sum(values[:length])
    matches = int(window == target)
    for end in range(length, len(values)):
        window += values[end] - values[end - length]
        matches += window == target
    return matches


if __name__ == '__main__':
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    count = next(tokens)
    values = [next(tokens) for _ in range(count)]
    target, length = next(tokens), next(tokens)
    with open(os.environ['OUTPUT_PATH'], 'w') as output:
        print(birthday(values, target, length), file=output)
