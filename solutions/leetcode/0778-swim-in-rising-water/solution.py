import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n=len(grid);h=[(grid[0][0],0,0)];seen=set()
        while h:
            t,r,c=heapq.heappop(h)
            if (r,c) in seen:continue
            seen.add((r,c))
            if r==n-1 and c==n-1:return t
            for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
                if 0<=a<n and 0<=b<n and (a,b) not in seen:heapq.heappush(h,(max(t,grid[a][b]),a,b))
