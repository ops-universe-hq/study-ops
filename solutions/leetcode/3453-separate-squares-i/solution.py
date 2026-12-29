class Solution:
    def separateSquares(self, squares):
        from collections import Counter
        events = Counter()
        total = 0
        for x,y,w in squares:
            events[y] += w
            events[y+w] -= w
            total += w*w
        area = width = prev = 0
        for y in sorted(events):
            nxt = area+width*(y-prev)
            if 2*nxt>=total:
                return prev+(total-2*area)/(2*width)
            area = nxt
            width += events[y]
            prev = y
