class Solution:
    def minimumOperations(self, root):
        level = [root]
        ans = 0
        while level:
            values = [node.val for node in level]
            pos = {x:i for i,x in enumerate(values)}
            for i,x in enumerate(sorted(values)):
                if x!=values[i]:
                    j = pos[x]
                    pos[values[i]] = j
                    values[i],values[j] = values[j],values[i]
                    ans += 1
            level = [v for u in level for v in (u.left,u.right) if v]
        return ans
