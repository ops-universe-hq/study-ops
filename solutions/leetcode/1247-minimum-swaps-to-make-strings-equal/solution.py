class Solution:
    def minimumSwap(self,s1,s2):
        a=b=0
        for x,y in zip(s1,s2):
            if x!=y:
                if x=='x': a+=1
                else: b+=1
        if (a+b)%2: return -1
        return a//2+b//2+2*(a%2)
