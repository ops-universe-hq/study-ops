class Solution:
    def reverseEvenLengthGroups(self, head):
        prev = head
        size = 2
        while prev.next:
            group = []
            node = prev.next
            while node and len(group)<size:
                group.append(node)
                node = node.next
            if len(group)%2==0:
                group.reverse()
            for cur in group:
                prev.next = cur
                prev = cur
            prev.next = node
            size += 1
        return head
