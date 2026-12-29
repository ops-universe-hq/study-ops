class Solution:
    def powerfulIntegers(self,x,y,bound):
        def powers(a):
            n=1
            while n<bound:
                yield n
                if a==1: break
                n*=a
        return list({a+b for a in powers(x) for b in powers(y) if a+b<=bound})
