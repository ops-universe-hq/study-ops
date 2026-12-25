class Solution:
    def numberOfBoomerangs(self,points):
        from collections import Counter
        total=0
        for x,y in points:
            d=Counter((x-a)**2+(y-b)**2 for a,b in points)
            total+=sum(v*(v-1) for v in d.values())
        return total
