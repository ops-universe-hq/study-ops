class Solution:
    def furthestBuilding(self,heights,bricks,ladders):
        from heapq import heappush,heappop
        h=[]
        for i,(x,y) in enumerate(zip(heights,heights[1:])):
            if y<=x: continue
            heappush(h,y-x)
            if len(h)>ladders: bricks-=heappop(h)
            if bricks<0: return i
        return len(heights)-1
