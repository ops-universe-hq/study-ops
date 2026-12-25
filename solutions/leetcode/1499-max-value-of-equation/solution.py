class Solution:
    def findMaxValueOfEquation(self, points, k):
        from collections import deque
        q = deque()
        ans = -float('inf')
        for x,y in points:
            while q and x-q[0][0]>k:
                q.popleft()
            if q:
                ans = max(ans,x+y+q[0][1])
            while q and q[-1][1]<=y-x:
                q.pop()
            q.append((x,y-x))
        return ans
