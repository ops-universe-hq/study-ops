class Solution:
    def findLength(self,color,radius):
        st=[]
        for x in zip(color,radius):
            if st and st[-1]==x: st.pop()
            else: st.append(x)
        return len(st)
