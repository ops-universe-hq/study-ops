class Solution:
    def countNoZeroPairs(self,n):
        dp={(0,True,True):1}
        for i,c in enumerate(str(n)[::-1]):
            nxt=Counter()
            for (carry,a,b),v in dp.items():
                for x in range(int(i==0),10 if a else 1):
                    y=(int(c)-x-carry)%10
                    if not b and y or i==0 and not y: continue
                    nxt[(x+y+carry)//10,x>0,y>0]+=v
            dp=nxt
        return sum(v for (c,a,b),v in dp.items() if not c)
