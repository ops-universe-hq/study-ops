class Solution:
    def mergeNodes(self, head):
        tail = head
        node = head.next
        total = 0
        while node:
            if node.val:
                total += node.val
            else:
                tail.next = ListNode(total)
                tail = tail.next
                total = 0
            node = node.next
        return head.next
