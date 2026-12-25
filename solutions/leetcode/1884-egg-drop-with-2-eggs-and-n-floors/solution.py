class Solution:
    def twoEggDrop(self, n: int) -> int:
        import math
        return math.ceil((-1 + math.sqrt(1 + 8 * n)) / 2)
