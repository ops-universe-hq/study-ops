class RideSharingSystem:
    def __init__(self):
        from collections import deque, OrderedDict
        self.drivers = deque()
        self.riders = OrderedDict()

    def addRider(self, riderId):
        self.riders[riderId] = None

    def addDriver(self, driverId):
        self.drivers.append(driverId)

    def matchDriverWithRider(self):
        if not self.drivers or not self.riders:
            return [-1,-1]
        return [self.drivers.popleft(),self.riders.popitem(last=False)[0]]

    def cancelRider(self, riderId):
        self.riders.pop(riderId,None)
