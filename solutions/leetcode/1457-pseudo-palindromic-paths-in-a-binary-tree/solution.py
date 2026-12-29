class Solution:
    def pseudoPalindromicPaths(self,root):
        stack=[(root,0)]
        count=0
        while stack:
            node,mask=stack.pop()
            mask^=1<<node.val
            if not node.left and not node.right:
                count+=mask.bit_count()<=1
            if node.left: stack.append((node.left,mask))
            if node.right: stack.append((node.right,mask))
        return count
