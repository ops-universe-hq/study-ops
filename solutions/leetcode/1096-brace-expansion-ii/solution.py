class Solution:
    def braceExpansionII(self, expression):
        stack = []
        union,cur = set(),{''}
        for ch in expression:
            if ch=='{':
                stack.append((union,cur))
                union,cur = set(),{''}
            elif ch==',':
                union |= cur
                cur = {''}
            elif ch=='}':
                vals = union|cur
                union,prev = stack.pop()
                cur = {a+b for a in prev for b in vals}
            else:
                cur = {a+ch for a in cur}
        return sorted(union|cur)
