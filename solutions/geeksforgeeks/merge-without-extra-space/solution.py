class Solution:
    def mergeArrays(self,a,b):
        n=len(a)
        size=n+len(b)
        gap=(size+1)//2
        while gap:
            for i in range(size-gap):
                j=i+gap
                if j<n:
                    if a[i]>a[j]: a[i],a[j]=a[j],a[i]
                elif i<n:
                    if a[i]>b[j-n]: a[i],b[j-n]=b[j-n],a[i]
                elif b[i-n]>b[j-n]:
                    b[i-n],b[j-n]=b[j-n],b[i-n]
            if gap==1: break
            gap=(gap+1)//2
