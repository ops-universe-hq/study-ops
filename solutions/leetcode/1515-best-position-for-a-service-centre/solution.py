class Solution:
    def getMinDistSum(self, positions):
        from math import hypot
        def best(x):
            def cost(y):
                return sum(hypot(x-a,y-b) for a,b in positions)
            l,r = 0,100
            for _ in range(65):
                a,b = (2*l+r)/3,(l+2*r)/3
                if cost(a)<cost(b):
                    r = b
                else:
                    l = a
            return cost(l)
        l,r = 0,100
        for _ in range(65):
            a,b = (2*l+r)/3,(l+2*r)/3
            if best(a)<best(b):
                r = b
            else:
                l = a
        return best(l)
