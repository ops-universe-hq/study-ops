class Solution:
    def deleteNode(self, root, key):
        def height(node):
            return node.height if node else 0
        def update(node):
            node.height = 1 + max(height(node.left), height(node.right))
        def balance(node):
            return height(node.left) - height(node.right) if node else 0
        def rotateRight(y):
            x = y.left
            middle = x.right
            x.right = y
            y.left = middle
            update(y); update(x)
            return x
        def rotateLeft(x):
            y = x.right
            middle = y.left
            y.left = x
            x.right = middle
            update(x); update(y)
            return y
        def remove(node, value):
            if node is None:
                return None
            if value < node.key:
                node.left = remove(node.left, value)
            elif value > node.key:
                node.right = remove(node.right, value)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                successor = node.right
                while successor.left:
                    successor = successor.left
                node.key = successor.key
                node.right = remove(node.right, successor.key)
            update(node)
            b = balance(node)
            if b > 1 and balance(node.left) >= 0:
                return rotateRight(node)
            if b > 1 and balance(node.left) < 0:
                node.left = rotateLeft(node.left)
                return rotateRight(node)
            if b < -1 and balance(node.right) <= 0:
                return rotateLeft(node)
            if b < -1 and balance(node.right) > 0:
                node.right = rotateRight(node.right)
                return rotateLeft(node)
            return node
        return remove(root, key)
