class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st=[]; ans=0; a=heights+[0]
        for i,h in enumerate(a):
            while st and a[st[-1]]>h:
                x=st.pop(); left=st[-1] if st else -1
                ans=max(ans,a[x]*(i-left-1))
            st.append(i)
        return ans
