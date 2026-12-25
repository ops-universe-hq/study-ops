class Solution:
    def insertToAVL(self, root, key):
        def height(node):
            return node.height if node else 0
        def update(node):
            node.height = 1 + max(height(node.left), height(node.right))
        def rotateRight(y):
            x = y.left
            middle = x.right
            x.right = y
            y.left = middle
            update(y)
            update(x)
            return x
        def rotateLeft(x):
            y = x.right
            middle = y.left
            y.left = x
            x.right = middle
            update(x)
            update(y)
            return y
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self.insertToAVL(root.left, key)
        elif key > root.key:
            root.right = self.insertToAVL(root.right, key)
        else:
            return root
        update(root)
        balance = height(root.left) - height(root.right)
        if balance > 1 and key < root.left.key:
            return rotateRight(root)
        if balance < -1 and key > root.right.key:
            return rotateLeft(root)
        if balance > 1 and key > root.left.key:
            root.left = rotateLeft(root.left)
            return rotateRight(root)
        if balance < -1 and key < root.right.key:
            root.right = rotateRight(root.right)
            return rotateLeft(root)
        return root
