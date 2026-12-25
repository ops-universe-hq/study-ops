class Solution:
    def visiblePoints(self, points, angle, location):
        from math import atan2,degrees
        x,y = location
        a = sorted(degrees(atan2(b-y,c-x)) for c,b in points if (c,b)!=(x,y))
        same = len(points)-len(a)
        a += [v+360 for v in a]
        i = best = 0
        for j,v in enumerate(a):
            while v-a[i]>angle+1e-10:
                i += 1
            best = max(best,j-i+1)
        return same+best
