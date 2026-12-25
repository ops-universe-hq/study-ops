class Solution:
    def constructRectangle(self, area: int) -> list[int]:
        import math
        w=math.isqrt(area)
        while area%w:w-=1
        return [area//w,w]
