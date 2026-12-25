import sys
from collections import defaultdict

data = list(map(int, sys.stdin.buffer.read().split()))
n, m, k = data[:3]
tracks = defaultdict(list)
idx = 3
for _ in range(k):
    row, start, end = data[idx:idx + 3]
    idx += 3
    tracks[row].append((start, end))
occupied = 0
for intervals in tracks.values():
    intervals.sort()
    left, right = intervals[0]
    for start, end in intervals[1:]:
        if start <= right + 1:
            right = max(right, end)
        else:
            occupied += right - left + 1
            left, right = start, end
    occupied += right - left + 1
print(n * m - occupied)
