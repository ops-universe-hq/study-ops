class Solution:
    def pathSum(self,root,targetSum):
        ans=[]
        path=[]
        def dfs(node,k):
            if not node: return
            path.append(node.val)
            k-=node.val
            if not node.left and not node.right and k==0: ans.append(path[:])
            dfs(node.left,k)
            dfs(node.right,k)
            path.pop()
        dfs(root,targetSum)
        return ans
