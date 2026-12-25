class Solution:
    def convertBST(self,root):
        total=0
        stack=[]
        p=root
        while p or stack:
            while p:
                stack.append(p)
                p=p.right
            p=stack.pop()
            total+=p.val
            p.val=total
            p=p.left
        return root
