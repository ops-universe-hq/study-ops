class Solution:
    def filterRestaurants(self, restaurants: list[list[int]], veganFriendly: int, maxPrice: int, maxDistance: int) -> list[int]:
        filtered = []
        for r_id, rating, vegan, price, distance in restaurants:
            if veganFriendly and not vegan:
                continue
            if price > maxPrice or distance > maxDistance:
                continue
            filtered.append((rating, r_id))

        filtered.sort(key=lambda x: (x[0], x[1]), reverse=True)
        return [r_id for rating, r_id in filtered]
