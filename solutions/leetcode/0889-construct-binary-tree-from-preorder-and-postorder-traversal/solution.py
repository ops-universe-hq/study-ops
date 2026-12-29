class Solution:
    def constructFromPrePost(self,preorder,postorder):
        stack=[]
        j=0
        for x in preorder:
            node=TreeNode(x)
            while stack and stack[-1].val==postorder[j]:
                stack.pop()
                j+=1
            if stack:
                if not stack[-1].left: stack[-1].left=node
                else: stack[-1].right=node
            stack.append(node)
        return stack[0]
