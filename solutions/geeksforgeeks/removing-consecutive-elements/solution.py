class Solution:
    def remove_special_consecutive(self,arr,x,y):
        out=[]
        for v in arr:
            if out and v in (x,y) and out[-1]==v: continue
            out.append(v)
        return out
