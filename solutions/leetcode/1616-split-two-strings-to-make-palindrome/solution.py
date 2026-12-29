class Solution:
    def checkPalindromeFormation(self,a,b):
        def test(x,y):
            i,j=0,len(x)-1
            while i<j and x[i]==y[j]:
                i+=1
                j-=1
            u,v=x[i:j+1],y[i:j+1]
            return u==u[::-1] or v==v[::-1]
        return test(a,b) or test(b,a)
