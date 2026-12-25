class Solution:
    def minSubtreeSumBST(self, target: int, root: 'Node') -> int:
        if root is None:
            return -1
        info = {}
        best = float('inf')
        stack = [(root, False)]
        empty = (True, float('inf'), float('-inf'), 0, 0)
        while stack:
            node, visited = stack.pop()
            if not visited:
                stack.append((node, True))
                if node.right: stack.append((node.right, False))
                if node.left: stack.append((node.left, False))
                continue
            left = info.get(id(node.left), empty) if node.left else empty
            right = info.get(id(node.right), empty) if node.right else empty
            value = node.data
            valid = left[0] and right[0] and left[2] < value < right[1]
            total = left[3] + value + right[3]
            size = left[4] + 1 + right[4]
            if valid and total == target:
                best = min(best, size)
            info[id(node)] = (valid, min(left[1], value), max(right[2], value), total, size)
        return -1 if best == float('inf') else best
