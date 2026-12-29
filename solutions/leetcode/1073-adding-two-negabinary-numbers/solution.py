class Solution:
    def addNegabinary(self,arr1,arr2):
        carry=0
        out=[]
        while arr1 or arr2 or carry:
            if arr1: carry+=arr1.pop()
            if arr2: carry+=arr2.pop()
            out.append(carry&1)
            carry=-(carry//2)
        while len(out)>1 and out[-1]==0: out.pop()
        return out[::-1]
