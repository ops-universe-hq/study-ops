class Solution:
    def minimumOperations(self, nums, start, goal):
        from collections import deque
        queue = deque([(start,0)])
        seen = {start}
        while queue:
            x,d = queue.popleft()
            for a in nums:
                for y in (x+a,x-a,x^a):
                    if y == goal:
                        return d+1
                    if 0<=y<=1000 and y not in seen:
                        seen.add(y)
                        queue.append((y,d+1))
        return -1
