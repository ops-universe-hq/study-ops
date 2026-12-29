class Solution:
    def maximizeSquareHoleArea(self, n, m, hBars, vBars):
        def width(bars):
            best = run = 1
            bars.sort()
            for a,b in zip(bars,bars[1:]):
                run = run+1 if b==a+1 else 1
                best = max(best,run)
            return best+1
        return min(width(hBars),width(vBars))**2
