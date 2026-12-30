class Solution:
    def internalAngles(self, sides):
        from math import acos, degrees
        a,b,c = sorted(sides)
        if a+b<=c:
            return []
        def angle(x,y,z):
            return degrees(acos((y*y+z*z-x*x)/(2*y*z)))
        return [angle(a,b,c),angle(b,c,a),angle(c,a,b)]
