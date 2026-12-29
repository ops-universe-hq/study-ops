class Solution:
    def findBestValue(self,arr,target):
        arr.sort()
        for i,x in enumerate(arr):
            n=len(arr)-i
            if x*n>=target:
                a,b=divmod(target,n)
                return a+int(2*b>n)
            target-=x
        return arr[-1]
