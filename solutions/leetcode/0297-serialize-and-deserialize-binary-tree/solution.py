class Codec:
    def serialize(self, root):
        nodes = [root]
        tokens = []
        for node in nodes:
            if node is None:
                tokens.append('#')
            else:
                tokens.append(str(node.val))
                nodes.extend((node.left,node.right))
        return ' '.join(tokens)

    def deserialize(self, data):
        nodes = [None if v=='#' else TreeNode(int(v)) for v in data.split()]
        children = iter(nodes[1:])
        for node in nodes:
            if node is not None:
                node.left = next(children)
                node.right = next(children)
        return nodes[0]
