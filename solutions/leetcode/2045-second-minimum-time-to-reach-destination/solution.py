class Solution:
    def secondMinimum(self, n, edges, time, change):
        g = [[] for _ in range(n+1)]
        for i,j in edges:
            g[i].append(j)
            g[j].append(i)
        times = [[] for _ in g]
        times[1].append(0)
        q = [(1,0)]
        for i,t in q:
            if t//change%2:
                t += change-t%change
            t += time
            for j in g[i]:
                if len(times[j])<2 and t not in times[j]:
                    times[j].append(t)
                    if j==n and len(times[j])==2:
                        return t
                    q.append((j,t))
        return -1
