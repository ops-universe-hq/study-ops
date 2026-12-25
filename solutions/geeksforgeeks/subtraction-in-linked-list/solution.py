class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Solution:
    def subLinkedList(self, head1, head2):
        def reverse(head):
            prev = None
            curr = head
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev

        def get_length(head):
            length = 0
            while head:
                length += 1
                head = head.next
            return length

        # Remove leading zeros
        while head1 and head1.data == 0:
            head1 = head1.next
        while head2 and head2.data == 0:
            head2 = head2.next

        if not head1 and not head2:
            return Node(0)
        if not head1:
            return head2
        if not head2:
            return head1

        len1 = get_length(head1)
        len2 = get_length(head2)

        if len1 < len2:
            head1, head2 = head2, head1
            len1, len2 = len2, len1
        elif len1 == len2:
            curr1, curr2 = head1, head2
            while curr1 and curr1.data == curr2.data:
                curr1 = curr1.next
                curr2 = curr2.next
            if not curr1:
                return Node(0)
            if curr2.data > curr1.data:
                head1, head2 = head2, head1

        head1 = reverse(head1)
        head2 = reverse(head2)

        dummy = Node(-1)
        curr = dummy
        borrow = 0

        curr1 = head1
        curr2 = head2

        while curr1 or curr2:
            val1 = curr1.data if curr1 else 0
            val2 = curr2.data if curr2 else 0

            val1 -= borrow
            if val1 < val2:
                val1 += 10
                borrow = 1
            else:
                borrow = 0

            curr.next = Node(val1 - val2)
            curr = curr.next

            if curr1:
                curr1 = curr1.next
            if curr2:
                curr2 = curr2.next

        res_head = reverse(dummy.next)

        # Remove leading zeros
        while res_head and res_head.data == 0 and res_head.next:
            res_head = res_head.next

        return res_head
