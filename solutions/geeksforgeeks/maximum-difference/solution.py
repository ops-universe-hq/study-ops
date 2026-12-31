class Solution:
    def findMaxDiff(self,arr):
        left=[]
        st=[]
        for x in arr:
            while st and st[-1]>=x: st.pop()
            left.append(st[-1] if st else 0)
            st.append(x)
        st=[]
        ans=0
        for x in reversed(arr):
            while st and st[-1]>=x: st.pop()
            ans=max(ans,abs(left.pop()-(st[-1] if st else 0)))
            st.append(x)
        return ans
