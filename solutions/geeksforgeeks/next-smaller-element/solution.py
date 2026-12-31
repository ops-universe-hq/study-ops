class Solution:
    def nextSmallerEle(self,arr):
        st=[]
        out=[]
        for x in reversed(arr):
            while st and st[-1]>=x: st.pop()
            out.append(st[-1] if st else -1)
            st.append(x)
        return out[::-1]
