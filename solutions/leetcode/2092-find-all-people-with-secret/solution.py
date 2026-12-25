class Solution:
    def findAllPeople(self, n, meetings, firstPerson):
        from itertools import groupby
        from collections import defaultdict
        known = {0,firstPerson}
        meetings.sort(key=lambda e:e[2])
        for t,events in groupby(meetings,key=lambda e:e[2]):
            adj = defaultdict(list)
            for a,b,_ in events:
                adj[a].append(b)
                adj[b].append(a)
            q = [x for x in adj if x in known]
            for x in q:
                for y in adj[x]:
                    if y not in known:
                        known.add(y)
                        q.append(y)
        return list(known)
