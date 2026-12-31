class Solution:
    def minLength(self,s):
        st=[]
        pairs=set('12 21 34 43 56 65 78 87 09 90'.split())
        for c in s:
            if st and st[-1]+c in pairs: st.pop()
            else: st.append(c)
        return len(st)
