class Solution:
    def rotateDLL(self, head, k):
        if not head or not k:
            return head
        tail = head
        while tail.next:
            tail = tail.next
        tail.next = head
        head.prev = tail
        for _ in range(k):
            head = head.next
        head.prev.next = None
        head.prev = None
        return head
