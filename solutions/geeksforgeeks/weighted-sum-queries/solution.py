class Solution:
    def findQuery(self,arr,queries):
        a,b,c=[0],[0],[0]
        for i,x in enumerate(arr,1):
            a.append(a[-1]+x)
            b.append(b[-1]+i*x)
            c.append(c[-1]+i*i*x)
        out=[]
        for l,r in queries:
            l-=1
            out.append((c[r]-c[l]-2*l*(b[r]-b[l])+l*l*(a[r]-a[l]))%1000000007)
        return out
