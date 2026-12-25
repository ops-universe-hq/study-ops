class Solution:
    def minimumTime(self, n, relations, time):
        graph = [[] for _ in time]
        deg = [0]*n
        for x,y in relations:
            graph[x-1].append(y-1)
            deg[y-1] += 1
        q = [i for i,d in enumerate(deg) if not d]
        end = time.copy()
        for i in q:
            for j in graph[i]:
                end[j] = max(end[j],end[i]+time[j])
                deg[j] -= 1
                if deg[j]==0:
                    q.append(j)
        return max(end)
