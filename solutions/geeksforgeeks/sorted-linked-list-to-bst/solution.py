class Solution:
    def sortedListToBST(self, head):
        length = 0
        node = head
        while node:
            length += 1
            node = node.next
        cursor = [head]
        def build(size):
            if size == 0:
                return None
            left_size = size // 2
            left = build(left_size)
            current = cursor[0]
            root = TNode(current.data)
            cursor[0] = current.next
            root.left = left
            root.right = build(size - left_size - 1)
            return root
        return build(length)
