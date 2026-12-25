class Solution:
    def getHint(self,secret,guess):
        from collections import Counter
        a=sum(x==y for x,y in zip(secret,guess))
        b=sum((Counter(secret)&Counter(guess)).values())-a
        return f'{a}A{b}B'
