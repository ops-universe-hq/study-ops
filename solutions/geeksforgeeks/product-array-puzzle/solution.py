class Solution:
    def productExceptSelf(self,arr):
        out=[]
        p=1
        for x in arr:
            out.append(p)
            p*=x
        p=1
        for i in reversed(range(len(arr))):
            out[i]*=p
            p*=arr[i]
        return out
