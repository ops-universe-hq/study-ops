class Solution:
    def constructArray(self,n,k):
        out=[]
        a,b=1,k+1
        while a<=b:
            out.append(a)
            if a<b: out.append(b)
            a+=1
            b-=1
        return out+list(range(k+2,n+1))
