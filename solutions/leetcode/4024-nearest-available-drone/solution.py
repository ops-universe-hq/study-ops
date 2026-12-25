class Solution:
    def nearestDrone(self, drones: list[list[int]], target: list[int]) -> int:
        tx, ty = target
        best_index = -1
        min_distance = float('inf')

        for i, (x, y, r) in enumerate(drones):
            dist = abs(x - tx) + abs(y - ty)
            if dist <= r:
                if dist < min_distance:
                    min_distance = dist
                    best_index = i

        return best_index
