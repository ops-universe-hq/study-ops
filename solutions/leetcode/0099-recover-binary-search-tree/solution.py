class Solution:
    def recoverTree(self,root):
        first=second=prev=None
        stack=[]
        while root or stack:
            while root:
                stack.append(root)
                root=root.left
            root=stack.pop()
            if prev and prev.val>root.val:
                first=first or prev
                second=root
            prev=root
            root=root.right
        first.val,second.val=second.val,first.val
