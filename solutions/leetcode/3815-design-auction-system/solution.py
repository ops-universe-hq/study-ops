class AuctionSystem:
    def __init__(self):
        self.bids = {}
        self.heaps = {}

    def addBid(self, userId, itemId, bidAmount):
        import heapq
        self.bids[itemId,userId] = bidAmount
        heapq.heappush(self.heaps.setdefault(itemId,[]),(-bidAmount,-userId))

    def updateBid(self, userId, itemId, newAmount):
        self.addBid(userId,itemId,newAmount)

    def removeBid(self, userId, itemId):
        del self.bids[itemId,userId]

    def getHighestBidder(self, itemId):
        import heapq
        heap = self.heaps.get(itemId,[])
        while heap:
            amount,user = heap[0]
            if self.bids.get((itemId,-user))==-amount:
                return -user
            heapq.heappop(heap)
        return -1
