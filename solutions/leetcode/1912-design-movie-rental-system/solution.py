from sortedcontainers import SortedList
from collections import defaultdict

class MovieRentingSystem:
    def __init__(self, n, entries):
        self.price = {}
        self.stock = defaultdict(SortedList)
        self.out = SortedList()
        for shop, movie, price in entries:
            self.price[shop, movie] = price
            self.stock[movie].add((price, shop))

    def search(self, movie):
        return [shop for price, shop in self.stock[movie][:5]]

    def rent(self, shop, movie):
        price = self.price[shop, movie]
        self.stock[movie].remove((price, shop))
        self.out.add((price, shop, movie))

    def drop(self, shop, movie):
        price = self.price[shop, movie]
        self.out.remove((price, shop, movie))
        self.stock[movie].add((price, shop))

    def report(self):
        return [[s, m] for _, s, m in self.out[:5]]
