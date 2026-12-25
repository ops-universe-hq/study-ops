import sys

def abbreviation(a, b):
    m = len(b)
    can = [False] * (m + 1)
    can[0] = True
    for ch in a:
        if ch.islower():
            upper = ch.upper()
            for j in range(m, 0, -1):
                if upper == b[j - 1]:
                    can[j] = can[j] or can[j - 1]
        else:
            for j in range(m, 0, -1):
                can[j] = can[j - 1] and ch == b[j - 1]
            can[0] = False
    return 'YES' if can[m] else 'NO'

parts = sys.stdin.buffer.read().decode().split()
q = int(parts[0])
out = []
for i in range(q):
    a, b = parts[1 + 2 * i], parts[2 + 2 * i]
    out.append(abbreviation(a, b))
print('\n'.join(out))
