class Solution:
    def delPos(self, head, k):
        node = head
        for _ in range(k-1):
            if not node:
                return head
            node = node.next
        if not node:
            return head
        if node.prev:
            node.prev.next = node.next
        else:
            head = node.next
        if node.next:
            node.next.prev = node.prev
        return head
