class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> list[int]:
        if not root:return []
        from collections import deque
        q=deque([root]);ans=[]
        while q:
            ans.append(max(node.val for node in q))
            for _ in range(len(q)):
                node=q.popleft()
                if node.left:q.append(node.left)
                if node.right:q.append(node.right)
        return ans
