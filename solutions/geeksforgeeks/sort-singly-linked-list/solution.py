class Solution:
    def sortLL(self, head):
        nodes = []
        while head:
            nodes.append(head)
            head = head.next
        nodes.sort(key=lambda node:node.data)
        for node in reversed(nodes):
            node.next = head
            head = node
        return head
