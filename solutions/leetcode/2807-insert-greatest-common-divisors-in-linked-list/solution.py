class Solution:
    def insertGreatestCommonDivisors(self, head):
        from math import gcd
        node = head
        while node.next:
            nxt = node.next
            node.next = ListNode(gcd(node.val,nxt.val),nxt)
            node = nxt
        return head
