from collections import defaultdict
class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        cols=defaultdict(list);stack=[(root,0,0)]
        while stack:
            node,x,y=stack.pop()
            if node:
                cols[x].append((y,node.val))
                stack.append((node.right,x+1,y+1));stack.append((node.left,x-1,y+1))
        return [[v for y,v in sorted(cols[x])] for x in sorted(cols)]
