class Solution:
    def rotate(self, head, k):
        if not head:
            return head
        tail = head
        n = 1
        while tail.next:
            tail = tail.next
            n += 1
        tail.next = head
        for _ in range(k%n):
            tail = tail.next
        head = tail.next
        tail.next = None
        return head
