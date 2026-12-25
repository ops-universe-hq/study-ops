class Solution:
    def maxTaskAssign(self, tasks, workers, pills, strength):
        from collections import deque
        tasks.sort()
        workers.sort()
        def ok(k):
            q = deque()
            i = used = 0
            for w in workers[len(workers)-k:]:
                while i<k and tasks[i]<=w+strength:
                    q.append(tasks[i])
                    i += 1
                if not q:
                    return False
                if q[0]<=w:
                    q.popleft()
                else:
                    used += 1
                    q.pop()
            return used<=pills
        l,r = 0,min(len(tasks),len(workers))
        while l<r:
            mid = (l+r+1)//2
            if ok(mid):
                l = mid
            else:
                r = mid-1
        return l
