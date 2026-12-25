class Solution:
    def deserialize(self,s):
        if s[0]!='[': return NestedInteger(int(s))
        stack=[]
        for i,c in enumerate(s):
            if c=='[':
                stack.append(NestedInteger())
                start=i+1
            elif c in ',]':
                if start<i: stack[-1].add(NestedInteger(int(s[start:i])))
                start=i+1
                if c==']':
                    node=stack.pop()
                    if stack: stack[-1].add(node)
        return node
