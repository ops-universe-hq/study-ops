class Solution:
    def findIntersection(self, a: list[int], b: list[int]) -> list[int]:
        b_set = set(b)
        return [x for x in a if x in b_set]
