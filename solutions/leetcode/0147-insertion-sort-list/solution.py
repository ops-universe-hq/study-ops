class Solution:
    def insertionSortList(self, head):
        dummy = ListNode()
        tail = dummy
        while head:
            nxt = head.next
            prev = tail if tail.val <= head.val else dummy
            while prev.next and prev.next.val <= head.val:
                prev = prev.next
            head.next = prev.next
            prev.next = head
            if not head.next:
                tail = head
            head = nxt
        return dummy.next
