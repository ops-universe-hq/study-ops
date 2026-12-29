class Solution:
    def splitList(self, head):
        slow = fast = head
        while fast.next is not head and fast.next.next is not head:
            slow = slow.next
            fast = fast.next.next
        if fast.next is not head:
            fast = fast.next
        second = slow.next
        slow.next = head
        fast.next = second
        return [head,second]
