class Solution:
    def kthLargestLevelSum(self, root, k):
        level = [root]
        sums = []
        while level:
            sums.append(sum(node.val for node in level))
            level = [v for u in level for v in (u.left,u.right) if v]
        return sorted(sums)[-k] if len(sums)>=k else -1
