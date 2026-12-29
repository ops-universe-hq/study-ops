class Solution:
    def reverse(self, head, k):
        tail = head
        first = None
        for _ in range(k):
            nxt = head.next
            head.next = first
            first,head = head,nxt
        second = None
        while head:
            nxt = head.next
            head.next = second
            second,head = head,nxt
        tail.next = second
        return first
