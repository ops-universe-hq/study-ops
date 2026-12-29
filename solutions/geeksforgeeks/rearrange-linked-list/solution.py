class Solution:
    def rearrangeEvenOdd(self, head):
        if not head:
            return head
        odd = head
        even = start = head.next
        while even and even.next:
            odd.next = even.next
            odd = odd.next
            even.next = odd.next
            even = even.next
        odd.next = start
        return head
