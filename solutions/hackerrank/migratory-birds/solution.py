import os
import sys


def migratory_birds(birds):
    counts = {}
    for bird in birds:
        counts[bird] = counts.get(bird, 0) + 1
    return min(counts, key=lambda bird: (-counts[bird], bird))


if __name__ == '__main__':
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    count = next(tokens)
    birds = [next(tokens) for _ in range(count)]
    with open(os.environ['OUTPUT_PATH'], 'w') as output:
        print(migratory_birds(birds), file=output)
