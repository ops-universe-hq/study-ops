import sys

MOD = 10**9 + 7


def legoBlocks(height, width):
    row = [0] * (width + 1)
    row[0] = 1
    for w in range(1, width + 1):
        row[w] = sum(row[w - brick] for brick in range(1, min(4, w) + 1)) % MOD
    total = [pow(row[w], height, MOD) for w in range(width + 1)]
    solid = [0] * (width + 1)
    solid[0] = 1
    for w in range(1, width + 1):
        ways = total[w]
        for split in range(1, w):
            ways -= solid[split] * total[w - split]
        solid[w] = ways % MOD
    return solid[width]


data = list(map(int, sys.stdin.buffer.read().split()))
if data:
    tests = data[0]
    results = []
    pos = 1
    for _ in range(tests):
        height, width = data[pos], data[pos + 1]
        pos += 2
        results.append(str(legoBlocks(height, width)))
    print("\n".join(results))
