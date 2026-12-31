class Solution:
    def isBalanced(self,s):
        pairs={')':'(',']':'[','}':'{'}
        st=[]
        for c in s:
            if c not in pairs: st.append(c)
            elif not st or st.pop()!=pairs[c]: return False
        return not st
