from collections import deque

class Solution:
    def rotation(self, n: int) -> list[int]:
        d = deque()
        for i in range(n, 0, -1):
            d.appendleft(i)
            for _ in range(i):
                d.appendleft(d.pop())
        return list(d)
