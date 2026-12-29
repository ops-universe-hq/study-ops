from collections import deque
d = deque()
ops = {f.__name__:f for f in (d.append,d.appendleft,d.pop,d.popleft)}
for _ in range(int(input())):
    op,*args = input().split()
    ops[op](*args)
print(*d)
