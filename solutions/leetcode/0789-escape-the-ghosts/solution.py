class Solution:
    def escapeGhosts(self,ghosts,target):
        a,b=target
        steps=abs(a)+abs(b)
        return all(abs(x-a)+abs(y-b)>steps for x,y in ghosts)
