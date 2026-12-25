import heapq
class Solution:
    def getSkyline(self, buildings: List[List[int]]) -> List[List[int]]:
        events=[]
        for l,r,h in buildings:
            events.append((l,-h,r)); events.append((r,0,0))
        events.sort(); heap=[(0,float('inf'))]; ans=[]; i=0
        while i<len(events):
            x=events[i][0]
            while i<len(events) and events[i][0]==x:
                _,neg_h,r=events[i]
                if neg_h: heapq.heappush(heap,(neg_h,r))
                i+=1
            while heap[0][1]<=x: heapq.heappop(heap)
            h=-heap[0][0]
            if not ans or ans[-1][1]!=h: ans.append([x,h])
        return ans
