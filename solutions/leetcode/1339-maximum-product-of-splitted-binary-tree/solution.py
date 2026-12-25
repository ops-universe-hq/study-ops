class Solution:
    def maxProduct(self, root):
        nodes = [root]
        for node in nodes:
            if node.left:
                nodes.append(node.left)
            if node.right:
                nodes.append(node.right)
        sums = {None: 0}
        for node in reversed(nodes):
            sums[node] = node.val + sums[node.left] + sums[node.right]
        total = sums[root]
        best = max(x * (total-x) for x in sums.values())
        return best % 1000000007
