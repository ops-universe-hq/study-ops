class Solution:
    def mirror(self,root):
        st=[root] if root else []
        while st:
            x=st.pop()
            x.left,x.right=x.right,x.left
            if x.left: st.append(x.left)
            if x.right: st.append(x.right)
        return root
