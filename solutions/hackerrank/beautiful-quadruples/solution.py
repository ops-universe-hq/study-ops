from collections import defaultdict


def beautifulQuadruples(a, b, c, d):
    a, b, c, d = sorted((a, b, c, d))
    xor_pairs = defaultdict(int)
    pair_count = 0
    total = 0
    zero_xor = 0

    for y in range(1, c + 1):
        if y <= b:
            for w in range(1, min(a, y) + 1):
                xor_pairs[w ^ y] += 1
            pair_count += min(a, y)

        total += pair_count * (d - y + 1)
        for z in range(y, d + 1):
            zero_xor += xor_pairs[y ^ z]

    return total - zero_xor


if __name__ == '__main__':
    a, b, c, d = map(int, input().split())
    print(beautifulQuadruples(a, b, c, d))
