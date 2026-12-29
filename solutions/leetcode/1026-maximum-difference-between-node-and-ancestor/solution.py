class Solution:
    def maxAncestorDiff(self,root):
        ans=0
        stack=[(root,root.val,root.val)]
        while stack:
            node,a,b=stack.pop()
            a,b=min(a,node.val),max(b,node.val)
            ans=max(ans,b-a)
            if node.left: stack.append((node.left,a,b))
            if node.right: stack.append((node.right,a,b))
        return ans
