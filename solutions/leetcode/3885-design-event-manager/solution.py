class EventManager:
    def __init__(self, events):
        import heapq
        self.active = dict(events)
        self.heap = [(-p,i) for i,p in events]
        heapq.heapify(self.heap)

    def updatePriority(self, eventId, newPriority):
        import heapq
        self.active[eventId] = newPriority
        heapq.heappush(self.heap,(-newPriority,eventId))

    def pollHighest(self):
        import heapq
        while self.heap:
            p,i = heapq.heappop(self.heap)
            if self.active.get(i)==-p:
                del self.active[i]
                return i
        return -1
