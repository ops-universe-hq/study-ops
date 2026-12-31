class Solution:
    def profit(self,arr):
        st=[]
        ans=0
        for x in reversed(arr):
            while st and st[-1]<x: st.pop()
            ans+=st[-1]-x if st else x
            st.append(x)
        return ans
