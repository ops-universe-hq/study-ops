class Solution:
    def validateOp(self,a,b):
        st=[]
        j=0
        for x in a:
            st.append(x)
            while st and st[-1]==b[j]:
                st.pop()
                j+=1
        return not st
