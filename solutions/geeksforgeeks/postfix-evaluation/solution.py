class Solution:
    def evaluatePostfix(self,arr):
        import operator
        ops={'+':operator.add,'-':operator.sub,'*':operator.mul,'/':operator.floordiv,'^':pow}
        st=[]
        for t in arr:
            if t in ops:
                b=st.pop()
                st.append(ops[t](st.pop(),b))
            else: st.append(int(t))
        return st[0]
