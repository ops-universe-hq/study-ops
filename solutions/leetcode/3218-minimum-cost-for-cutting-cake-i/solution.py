class Solution:
    def minimumCost(self, m, n, horizontalCut, verticalCut):
        cuts = [(v,0) for v in horizontalCut]+[(v,1) for v in verticalCut]
        pieces = [1,1]
        total = 0
        for price,d in sorted(cuts,reverse=True):
            total += price*pieces[1-d]
            pieces[d] += 1
        return total
