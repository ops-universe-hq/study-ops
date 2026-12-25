from collections import deque
class Solution:
    def shortestRange(self, root):
        if root is None:
            return [0, 0]
        items = []
        q = deque([(root, 0)])
        levels = 0
        while q:
            node, level = q.popleft()
            levels = max(levels, level + 1)
            items.append((node.data, level))
            if node.left: q.append((node.left, level + 1))
            if node.right: q.append((node.right, level + 1))
        items.sort()
        count = [0] * levels
        have = left = 0
        best_gap = float('inf')
        best_x = float('inf')
        best_y = float('inf')
        for value, level in items:
            if count[level] == 0: have += 1
            count[level] += 1
            while have == levels:
                x = items[left][0]
                gap = value - x
                if gap < best_gap or (gap == best_gap and x < best_x):
                    best_gap, best_x, best_y = gap, x, value
                old_level = items[left][1]
                count[old_level] -= 1
                if count[old_level] == 0: have -= 1
                left += 1
        return [best_x, best_y]
