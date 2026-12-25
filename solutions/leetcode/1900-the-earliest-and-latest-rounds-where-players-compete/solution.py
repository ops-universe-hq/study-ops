class Solution:
    def earliestAndLatest(self, n, firstPlayer, secondPlayer):
        from functools import cache
        @cache
        def dp(n,a,b):
            if a+b==n+1:
                return 1,1
            states = {(1,1)}
            for i in range(1,(n+1)//2+1):
                j = n+1-i
                choices = {i,j}
                locked = choices&{a,b}
                nxt = set()
                for x,y in states:
                    for z in locked or choices:
                        nxt.add((x+(z<a),y+(z<b)))
                states = nxt
            vals = [dp((n+1)//2,x,y) for x,y in states]
            return 1+min(x for x,y in vals),1+max(y for x,y in vals)
        return list(dp(n,firstPlayer,secondPlayer))
