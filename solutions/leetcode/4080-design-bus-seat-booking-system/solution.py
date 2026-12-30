class BusBooking:
    def __init__(self, n):
        self.cost = {}
        self.total = 0

    def toggle(self, seat):
        if seat in self.cost:
            self.total -= self.cost.pop(seat)
            return
        middle = {'A':'B','D':'C'}.get(seat[0])
        delay = 3 if middle and middle+seat[1:] in self.cost else 1
        self.cost[seat] = delay
        self.total += delay

    def getTotalTime(self):
        return self.total

    def getMinTime(self):
        return len(self.cost)
