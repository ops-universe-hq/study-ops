class Solution:
    def numBusesToDestination(self, routes, source, target):
        from collections import defaultdict,deque
        stops=defaultdict(list)
        for i,r in enumerate(routes):
            for x in r: stops[x].append(i)
        q=deque([(source,0)])
        seen={source}
        used=set()
        while q:
            x,d=q.popleft()
            if x==target: return d
            for i in stops[x]:
                if i in used: continue
                used.add(i)
                for y in routes[i]:
                    if y not in seen:
                        seen.add(y)
                        q.append((y,d+1))
        return -1
