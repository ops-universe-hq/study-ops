class Solution:
    def makeBeautiful(self,arr):
        st=[]
        for x in arr:
            if st and (st[-1]<0)!=(x<0): st.pop()
            else: st.append(x)
        return st
