class Solution:
    def nextGreater(self,arr):
        n=len(arr)
        out=[-1]*n
        st=[]
        for i in range(2*n):
            x=arr[i%n]
            while st and arr[st[-1]]<x: out[st.pop()]=x
            if i<n: st.append(i)
        return out
