class Solution:
    def totalFruit(self,fruits):
        from collections import Counter
        c=Counter()
        l=ans=0
        for i,x in enumerate(fruits):
            c[x]+=1
            while len(c)>2:
                y=fruits[l]
                c[y]-=1
                if not c[y]: del c[y]
                l+=1
            ans=max(ans,i-l+1)
        return ans
