class Solution:
    def canIWin(self,maxChoosableInteger,desiredTotal):
        from functools import cache
        n=maxChoosableInteger
        if desiredTotal<=n: return True
        if n*(n+1)//2<desiredTotal: return False
        @cache
        def win(mask,left):
            for i in range(n,0,-1):
                bit=1<<i
                if mask&bit: continue
                if i>=left or not win(mask|bit,left-i): return True
            return False
        return win(0,desiredTotal)
