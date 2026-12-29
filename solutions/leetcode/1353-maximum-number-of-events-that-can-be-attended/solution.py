class Solution:
    def maxEvents(self,events):
        from heapq import heappop,heappush
        events.sort(reverse=True)
        h=[]
        day=ans=0
        while events or h:
            if not h: day=max(day,events[-1][0])
            while events and events[-1][0]<=day:
                heappush(h,events.pop()[1])
            while h and h[0]<day: heappop(h)
            if h:
                heappop(h)
                ans+=1
                day+=1
        return ans
