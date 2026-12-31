class Solution:
    def postToPre(self,s):
        st=[]
        for c in s:
            if c.isalnum(): st.append(c)
            else:
                b,a=st.pop(),st.pop()
                st.append(c+a+b)
        return st.pop()
