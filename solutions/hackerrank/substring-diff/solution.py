import sys

def longest(k, a, b):
    best = 0
    n, m = len(a), len(b)
    for offset in range(-n + 1, m):
        i = max(0, -offset)
        j = i + offset
        left = 0
        mismatches = 0
        for right in range(min(n - i, m - j)):
            if a[i + right] != b[j + right]:
                mismatches += 1
            while mismatches > k:
                if a[i + left] != b[j + left]:
                    mismatches -= 1
                left += 1
            best = max(best, right - left + 1)
    return best

data = sys.stdin.buffer.read().split()
t = int(data[0])
answers = []
idx = 1
for _ in range(t):
    k = int(data[idx])
    a = data[idx + 1].decode()
    b = data[idx + 2].decode()
    idx += 3
    answers.append(str(longest(k, a, b)))
print("\n".join(answers))
