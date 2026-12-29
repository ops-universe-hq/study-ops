class FoodRatings:
    def __init__(self, foods, cuisines, ratings):
        self.cuisine = dict(zip(foods,cuisines))
        self.rating = {}
        self.heaps = {}
        for food,rating in zip(foods,ratings):
            self.changeRating(food,rating)

    def changeRating(self, food, newRating):
        import heapq
        self.rating[food] = newRating
        heap = self.heaps.setdefault(self.cuisine[food],[])
        heapq.heappush(heap,(-newRating,food))

    def highestRated(self, cuisine):
        import heapq
        heap = self.heaps[cuisine]
        while self.rating[heap[0][1]]!=-heap[0][0]:
            heapq.heappop(heap)
        return heap[0][1]
