class Solution:
    def preToPost(self,s):
        st=[]
        for c in reversed(s):
            if c.isalnum(): st.append(c)
            else:
                a,b=st.pop(),st.pop()
                st.append(a+b+c)
        return st.pop()
