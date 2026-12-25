class Solution:
    def lemonadeChange(self, bills):
        a=b=0
        for x in bills:
            if x==5: a+=1
            elif x==10:
                a-=1
                b+=1
            elif b:
                b-=1
                a-=1
            else: a-=3
            if a<0: return False
        return True
