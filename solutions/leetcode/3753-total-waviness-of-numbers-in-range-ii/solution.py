class Solution:
    def totalWaviness(self,num1,num2):
        def total(n):
            s=str(n)
            @cache
            def go(i,a,b,tight):
                if i==len(s): return 1,0
                limit=int(s[i]) if tight else 9
                cnt=ans=0
                for x in range(limit+1):
                    y=-1 if b==-1 and x==0 else x
                    c,v=go(i+1,b,y,tight and x==limit)
                    cnt+=c
                    ans+=v
                    if a>=0 and (a<b>x or a>b<x): ans+=c
                return cnt,ans
            return go(0,-1,-1,True)[1]
        return total(num2)-total(num1-1)
