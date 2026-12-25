class Solution:
    def minProductSum(self, a: list[int], b: list[int]) -> int:
        a.sort()
        b.sort(reverse=True)
        return sum(x * y for x, y in zip(a, b))
