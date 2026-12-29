class Solution:
    def reconstructMatrix(self,upper,lower,colsum):
        upper-=colsum.count(2)
        lower-=colsum.count(2)
        if min(upper,lower)<0 or upper+lower!=colsum.count(1): return []
        a=[]
        b=[]
        for x in colsum:
            v=int(x==2 or (x==1 and upper>0))
            if x==1: upper-=v
            a.append(v)
            b.append(x-v)
        return [a,b]
