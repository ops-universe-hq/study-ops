class Solution:
    def checkRedundancy(self,s):
        st=[]
        for c in s:
            if c=='(' or c in '+-*/': st.append(c)
            elif c==')':
                if st[-1]=='(': return True
                while st.pop()!='(': pass
        return False
