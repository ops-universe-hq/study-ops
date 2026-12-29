class Solution:
    def minNumberOfFrogs(self,croakOfFrogs):
        counts=[0]*5
        best=active=0
        for c in croakOfFrogs:
            i='croak'.index(c)
            if i:
                if counts[i-1]==0: return -1
                counts[i-1]-=1
            else:
                active+=1
                best=max(best,active)
            counts[i]+=1
            if i==4: active-=1
        return -1 if active else best
