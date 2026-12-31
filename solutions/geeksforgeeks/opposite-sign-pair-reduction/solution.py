class Solution:
    def reducePairs(self,arr):
        st=[]
        for x in arr:
            while st and st[-1]*x<0:
                if abs(st[-1])>=abs(x):
                    if abs(st[-1])==abs(x): st.pop()
                    break
                st.pop()
            else: st.append(x)
        return st
