class Solution:
    def evaluateInfix(self,arr):
        import operator
        ops={'+':operator.add,'-':operator.sub,'*':operator.mul,'/':operator.floordiv,'^':pow}
        p={'+':1,'-':1,'*':2,'/':2,'^':3}
        nums=[]
        st=[]
        def apply():
            b=nums.pop()
            a=nums.pop()
            nums.append(ops[st.pop()](a,b))
        for t in arr:
            if t=='(': st.append(t)
            elif t==')':
                while st[-1]!='(': apply()
                st.pop()
            elif t in ops:
                while st and st[-1]!='(' and (p[st[-1]]>p[t] or (t!='^' and p[st[-1]]==p[t])): apply()
                st.append(t)
            else: nums.append(int(t))
        while st: apply()
        return nums[0]
