class Solution:
    def correctBST(self, root: 'Node') -> 'Node':
        first = middle = last = prev = None
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            if prev is not None and prev.data > node.data:
                if first is None:
                    first, middle = prev, node
                else:
                    last = node
            prev = node
            node = node.right
        if first is not None:
            second = last if last is not None else middle
            first.data, second.data = second.data, first.data
        return root
