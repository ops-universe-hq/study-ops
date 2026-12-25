class Solution:
    def minInteger(self, num, k):
        from collections import deque
        from sortedcontainers import SortedList
        pos = [deque() for _ in range(10)]
        for i,c in enumerate(num):
            pos[int(c)].append(i)
        removed = SortedList()
        ans = []
        for _ in num:
            for q in pos:
                if q:
                    i = q[0]
                    cost = i-removed.bisect_left(i)
                    if cost<=k:
                        k -= cost
                        ans.append(num[i])
                        removed.add(q.popleft())
                        break
        return ''.join(ans)
