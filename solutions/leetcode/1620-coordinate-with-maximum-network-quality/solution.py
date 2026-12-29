class Solution:
    def bestCoordinate(self,towers,radius):
        ans=[0,0]
        best=0
        for i in range(51):
            for j in range(51):
                total=0
                for x,y,q in towers:
                    d=(x-i)**2+(y-j)**2
                    if d<=radius**2: total+=int(q/(1+d**0.5))
                if total>best: best,ans=total,[i,j]
        return ans
