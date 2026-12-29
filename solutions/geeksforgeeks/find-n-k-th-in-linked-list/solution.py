class Solution:
    def fractionalNode(self, head, k):
        node = head
        i = 0
        while head:
            if i and i%k==0:
                node = node.next
            i += 1
            head = head.next
        return node.data
