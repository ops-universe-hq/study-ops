class Solution:
    def busiestServers(self, k, arrival, load):
        from sortedcontainers import SortedList
        from heapq import heappop,heappush
        free = SortedList(range(k))
        q = []
        counts = [0]*k
        for i,t in enumerate(arrival):
            while q and q[0][0]<=t:
                free.add(heappop(q)[1])
            if free:
                j = free.pop(free.bisect_left(i%k)%len(free))
                counts[j] += 1
                heappush(q,(t+load[i],j))
        m = max(counts)
        return [i for i,v in enumerate(counts) if v==m]
