class Solution:
    def postToInfix(self,s):
        st=[]
        for c in s:
            if c.isalnum(): st.append(c)
            else:
                b,a=st.pop(),st.pop()
                st.append('('+a+c+b+')')
        return st.pop()
