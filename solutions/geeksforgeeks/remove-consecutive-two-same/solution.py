class Solution:
    def removePair(self,s):
        st=[]
        for x in s:
            if st and st[-1]==x: st.pop()
            else: st.append(x)
        return ''.join(st) or '-1'
