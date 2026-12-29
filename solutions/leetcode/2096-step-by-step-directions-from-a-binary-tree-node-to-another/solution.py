class Solution:
    def getDirections(self, root, startValue, destValue):
        parent = {}
        stack = [root]
        while stack:
            node = stack.pop()
            for child,direction in ((node.left,'L'),(node.right,'R')):
                if child:
                    parent[child.val] = node.val,direction
                    stack.append(child)
        def path(x):
            ans = []
            while x in parent:
                x,d = parent[x]
                ans.append(d)
            return ans
        a,b = path(startValue),path(destValue)
        while a and b and a[-1]==b[-1]:
            a.pop()
            b.pop()
        return 'U'*len(a)+''.join(reversed(b))
