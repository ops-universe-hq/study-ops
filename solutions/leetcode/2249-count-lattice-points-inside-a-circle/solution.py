class Solution:
    def countLatticePoints(self, circles: list[list[int]]) -> int:
        points=set()
        for x,y,r in circles:
            for a in range(x-r,x+r+1):
                for b in range(y-r,y+r+1):
                    if (a-x)**2+(b-y)**2<=r*r:points.add((a,b))
        return len(points)
