class Solution:
    def removeNodes(self, head):
        stack = []
        while head:
            while stack and stack[-1].val<head.val:
                stack.pop()
            stack.append(head)
            head = head.next
        for a,b in zip(stack,stack[1:]):
            a.next = b
        return stack[0]
