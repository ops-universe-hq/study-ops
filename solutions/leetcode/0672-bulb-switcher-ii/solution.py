class Solution:
    def flipLights(self,n,presses):
        if presses==0: return 1
        if n==1: return 2
        if n==2: return 3 if presses==1 else 4
        return [1,4,7,8][min(presses,3)]
