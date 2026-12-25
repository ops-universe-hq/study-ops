class Solution:
    def trapRainWater(self, heightMap):
        import heapq
        m,n = len(heightMap),len(heightMap[0])
        q = [(h,i,j) for i,row in enumerate(heightMap) for j,h in enumerate(row) if i in (0,m-1) or j in (0,n-1)]
        heapq.heapify(q)
        seen = {(i,j) for h,i,j in q}
        ans = 0
        while q:
            h,i,j = heapq.heappop(q)
            for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<x<m-1 and 0<y<n-1 and (x,y) not in seen:
                    seen.add((x,y))
                    z = heightMap[x][y]
                    ans += max(0,h-z)
                    heapq.heappush(q,(max(h,z),x,y))
        return ans
