class Solution:
    def stoneGameVI(self,aliceValues,bobValues):
        pairs=sorted(zip(aliceValues,bobValues),key=sum,reverse=True)
        d=sum(a if i%2==0 else -b for i,(a,b) in enumerate(pairs))
        return (d>0)-(d<0)
