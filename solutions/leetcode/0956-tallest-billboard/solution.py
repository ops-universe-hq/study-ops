class Solution:
    def tallestBillboard(self, rods):
        d = {0:0}
        for x in rods:
            for gap,h in list(d.items()):
                d[gap+x] = max(d.get(gap+x,0),h)
                k = abs(gap-x)
                d[k] = max(d.get(k,0),h+min(x,gap))
        return d[0]
