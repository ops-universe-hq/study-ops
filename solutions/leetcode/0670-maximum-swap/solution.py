class Solution:
    def maximumSwap(self,num):
        a=list(str(num))
        last={x:i for i,x in enumerate(a)}
        for i,x in enumerate(a):
            for y in '9876543210':
                if y<=x: break
                if last.get(y,-1)>i:
                    j=last[y]
                    a[i],a[j]=a[j],a[i]
                    return int(''.join(a))
        return num
