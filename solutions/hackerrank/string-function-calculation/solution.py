import sys

t = sys.stdin.readline().strip()
nexts = [{} for _ in range(2 * len(t) + 1)]
link = [-1] * (2 * len(t) + 1)
length = [0] * (2 * len(t) + 1)
occ = [0] * (2 * len(t) + 1)
size, last = 1, 0
for ch in t:
    cur = size
    size += 1
    length[cur] = length[last] + 1
    occ[cur] = 1
    p = last
    while p >= 0 and ch not in nexts[p]:
        nexts[p][ch] = cur
        p = link[p]
    if p < 0:
        link[cur] = 0
    else:
        q = nexts[p][ch]
        if length[p] + 1 == length[q]:
            link[cur] = q
        else:
            clone = size
            size += 1
            nexts[clone] = nexts[q].copy()
            length[clone] = length[p] + 1
            link[clone] = link[q]
            while p >= 0 and nexts[p].get(ch) == q:
                nexts[p][ch] = clone
                p = link[p]
            link[q] = link[cur] = clone
    last = cur
order = sorted(range(size), key=length.__getitem__)
for state in reversed(order[1:]):
    occ[link[state]] += occ[state]
print(max(length[i] * occ[i] for i in range(size)))
