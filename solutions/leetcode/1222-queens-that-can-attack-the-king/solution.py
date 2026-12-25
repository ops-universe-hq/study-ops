class Solution:
    def queensAttacktheKing(self, queens: list[list[int]], king: list[list[int]]) -> list[list[int]]:
        queen_set = {tuple(q) for q in queens}
        result = []

        directions = [
            (-1, 0), (1, 0), (0, -1), (0, 1),
            (-1, -1), (-1, 1), (1, -1), (1, 1)
        ]

        for dx, dy in directions:
            x, y = king[0] + dx, king[1] + dy
            while 0 <= x < 8 and 0 <= y < 8:
                if (x, y) in queen_set:
                    result.append([x, y])
                    break
                x += dx
                y += dy

        return result
