class Solution:
    def countRectangles(self, rectangles: list[list[int]], points: list[list[int]]) -> list[int]:
        import bisect
        byheight=[[] for _ in range(101)]
        for w,h in rectangles:byheight[h].append(w)
        for arr in byheight:arr.sort()
        return [sum(len(byheight[h])-bisect.bisect_left(byheight[h],x) for h in range(y,101)) for x,y in points]
