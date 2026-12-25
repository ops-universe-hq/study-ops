class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class Solution:
    def verticalOrder(self, root):
        if not root:
            return []

        from collections import defaultdict, deque

        col_table = defaultdict(list)
        queue = deque([(root, 0)])

        min_col = 0
        max_col = 0

        while queue:
            node, col = queue.popleft()
            if node:
                col_table[col].append(node.data)
                min_col = min(min_col, col)
                max_col = max(max_col, col)

                queue.append((node.left, col - 1))
                queue.append((node.right, col + 1))

        result = []
        for i in range(min_col, max_col + 1):
            result.append(col_table[i])

        return result
