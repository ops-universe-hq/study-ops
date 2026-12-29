class Solution:
    def minimumOperationsToMakeEqual(self, x, y):
        from collections import deque
        queue = deque([(x,0)])
        seen = {x}
        while queue:
            v,d = queue.popleft()
            if v==y:
                return d
            options = [v-1,v+1]
            for factor in (5,11):
                if v%factor==0:
                    options.append(v//factor)
            for z in options:
                if z>0 and z not in seen:
                    seen.add(z)
                    queue.append((z,d+1))
