class Solution:
    def recoverFromPreorder(self, traversal):
        import re
        stack = []
        for d,x in re.findall(r'(-*)(\d+)',traversal):
            node = TreeNode(int(x))
            del stack[len(d):]
            if stack:
                if not stack[-1].left:
                    stack[-1].left = node
                else:
                    stack[-1].right = node
            stack.append(node)
        return stack[0]
