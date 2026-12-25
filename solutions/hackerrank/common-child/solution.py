import sys
s1, s2 = sys.stdin.buffer.read().split()
positions = [0] * 26
for i, ch in enumerate(s2):
    positions[ch - 65] |= 1 << i
state = 0
for ch in s1:
    x = positions[ch - 65] | state
    state = x & ~(x - ((state << 1) | 1))
print(state.bit_count())
