from collections import Counter
s = input().strip()
need = {ch: count // 2 for ch, count in Counter(s).items()}
remaining = Counter(s)
used = Counter()
stack = []
for ch in reversed(s):
    remaining[ch] -= 1
    if used[ch] == need[ch]:
        continue
    while stack and stack[-1] > ch and used[stack[-1]] - 1 + remaining[stack[-1]] >= need[stack[-1]]:
        used[stack.pop()] -= 1
    stack.append(ch)
    used[ch] += 1
print(''.join(stack))
