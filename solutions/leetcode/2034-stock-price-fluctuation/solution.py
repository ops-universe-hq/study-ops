class StockPrice:
    def __init__(self):
        self.latest = 0
        self.prices = {}
        self.low = []
        self.high = []

    def update(self, timestamp, price):
        import heapq
        self.latest = max(self.latest,timestamp)
        self.prices[timestamp] = price
        heapq.heappush(self.low,(price,timestamp))
        heapq.heappush(self.high,(-price,timestamp))

    def current(self):
        return self.prices[self.latest]

    def maximum(self):
        import heapq
        while -self.high[0][0] != self.prices[self.high[0][1]]:
            heapq.heappop(self.high)
        return -self.high[0][0]

    def minimum(self):
        import heapq
        while self.low[0][0] != self.prices[self.low[0][1]]:
            heapq.heappop(self.low)
        return self.low[0][0]
