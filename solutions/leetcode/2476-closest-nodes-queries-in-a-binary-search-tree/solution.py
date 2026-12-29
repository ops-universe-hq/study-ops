class Solution:
    def closestNodes(self, root, queries):
        from bisect import bisect_left,bisect_right
        values = []
        stack = []
        while stack or root:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            values.append(root.val)
            root = root.right
        ans = []
        for x in queries:
            i = bisect_right(values,x)
            j = bisect_left(values,x)
            ans.append([values[i-1] if i else -1,values[j] if j<len(values) else -1])
        return ans
