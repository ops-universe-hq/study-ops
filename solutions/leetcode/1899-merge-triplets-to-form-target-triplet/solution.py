class Solution:
    def mergeTriplets(self,triplets,target):
        best=[0]*3
        for t in triplets:
            if all(x<=y for x,y in zip(t,target)):
                best=list(map(max,best,t))
        return best==target
