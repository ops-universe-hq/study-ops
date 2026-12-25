# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        # Count the number of nodes in the linked list
        def get_size(node):
            size = 0
            while node:
                size += 1
                node = node.next
            return size

        size = get_size(head)

        # We will use a nonlocal pointer to traverse the linked list in-order
        self.head = head

        def convert(left, right):
            if left > right:
                return None

            mid = (left + right) // 2

            # Recursively build the left subtree
            left_child = convert(left, mid - 1)

            # Allocate the current node with the value from the linked list
            node = TreeNode(self.head.val)
            node.left = left_child

            # Move the linked list pointer forward
            self.head = self.head.next

            # Recursively build the right subtree
            node.right = convert(mid + 1, right)

            return node

        return convert(0, size - 1)
