class Solution:
    def insertAtFront(self, head, x):
        node = Node(x)
        node.next = head
        return node
