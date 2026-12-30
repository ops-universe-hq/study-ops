class Solution:
    def canRemoveAll(self, types, colors, groupSize):
        stack = []
        for t,c in zip(types,colors):
            if not stack or stack[-1][:2] != [t,c]:
                stack.append([t,c,0])
            stack[-1][2] += 1
            if stack[-1][2] == groupSize[t]:
                stack.pop()
        return not stack
