class MyCalendar:
    def __init__(self):
        self.events=[]
    def book(self,startTime,endTime):
        from bisect import bisect_left
        i=bisect_left(self.events,(startTime,endTime))
        if i and self.events[i-1][1]>startTime: return False
        if i<len(self.events) and self.events[i][0]<endTime: return False
        self.events.insert(i,(startTime,endTime))
        return True
