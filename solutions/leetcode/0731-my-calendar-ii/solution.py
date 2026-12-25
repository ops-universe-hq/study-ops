class MyCalendarTwo:
    def __init__(self):
        self.events=[]
        self.double=[]
    def book(self, startTime, endTime):
        a,b=startTime,endTime
        for x,y in self.double:
            if a<y and x<b: return False
        for x,y in self.events:
            if a<y and x<b:
                self.double.append((max(a,x),min(b,y)))
        self.events.append((a,b))
        return True
