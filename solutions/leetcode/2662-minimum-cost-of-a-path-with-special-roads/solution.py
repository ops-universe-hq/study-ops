class Solution:
    def minimumCost(self, start, target, specialRoads):
        import heapq
        heap = [(0,*start)]
        seen = set()
        ans = float('inf')
        while heap:
            cost,x,y = heapq.heappop(heap)
            if (x,y) in seen:
                continue
            seen.add((x,y))
            ans = min(ans,cost+abs(x-target[0])+abs(y-target[1]))
            for a,b,c,d,w in specialRoads:
                if (c,d) not in seen:
                    heapq.heappush(heap,(cost+abs(x-a)+abs(y-b)+w,c,d))
        return ans
