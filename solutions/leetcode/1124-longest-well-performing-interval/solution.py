class Solution:
    def longestWPI(self,hours):
        first={0:-1}
        best=s=0
        for i,x in enumerate(hours):
            s+=1 if x>8 else -1
            first.setdefault(s,i)
            if s>0: best=i+1
            elif s-1 in first: best=max(best,i-first[s-1])
        return best
