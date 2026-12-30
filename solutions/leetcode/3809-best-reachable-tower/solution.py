class Solution:
    def bestTower(self, towers, center, radius):
        a,b = center
        candidates = ((-q,x,y) for x,y,q in towers if abs(x-a)+abs(y-b)<=radius)
        _,x,y = min(candidates,default=(0,-1,-1))
        return [x,y]
