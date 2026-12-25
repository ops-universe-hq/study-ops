def substrCount(n, s):
    groups = []
    i = 0
    while i < n:
        j = i
        while j < n and s[j] == s[i]: j += 1
        groups.append((s[i], j-i))
        i = j
    total = sum(length * (length + 1) // 2 for _, length in groups)
    for i in range(1, len(groups)-1):
        if groups[i][1] == 1 and groups[i-1][0] == groups[i+1][0]:
            total += min(groups[i-1][1], groups[i+1][1])
    return total
import os
n = int(input().strip())
s = input().strip()
with open(os.environ['OUTPUT_PATH'], 'w') as f:
    f.write(str(substrCount(n, s)) + '\n')
