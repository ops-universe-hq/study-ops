class Solution:
    def pathSum(self,root,targetSum):
        from collections import Counter
        seen=Counter({0:1})
        def dfs(node,s):
            if not node: return 0
            s+=node.val
            ans=seen[s-targetSum]
            seen[s]+=1
            ans+=dfs(node.left,s)+dfs(node.right,s)
            seen[s]-=1
            return ans
        return dfs(root,0)
