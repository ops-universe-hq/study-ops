class Solution:
    def linkedListToBinaryTree(self, head):
        if not head:
            return None
        nodes = []
        while head:
            nodes.append(Node(head.data))
            head = head.next
        for i in range(1, len(nodes)):
            parent = nodes[(i-1)//2]
            if i % 2:
                parent.left = nodes[i]
            else:
                parent.right = nodes[i]
        return nodes[0]
