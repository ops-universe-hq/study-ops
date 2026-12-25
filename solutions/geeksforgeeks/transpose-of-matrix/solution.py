class Solution:
    def transpose(self, mat: list[list[int]]) -> list[list[int]]:
        return [list(row) for row in zip(*mat)]
