class Solution:
    def convertToDLL(self, root):
        head = tail = None
        stack = [(root,None)]
        while stack:
            node,parent = stack.pop()
            if node.left or node.right:
                if node.right: stack.append((node.right,node))
                if node.left: stack.append((node.left,node))
                continue
            if parent is not None:
                if parent.left is node: parent.left = None
                else: parent.right = None
            node.left = tail
            if tail: tail.right = node
            else: head = node
            tail = node
        return head
