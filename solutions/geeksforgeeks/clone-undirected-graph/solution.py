class Solution:
    def cloneGraph(self, node):
        if node is None: return None
        clones = {node:Node(node.val,[])}
        stack = [node]
        while stack:
            u = stack.pop()
            for v in u.neighbors:
                if v not in clones:
                    clones[v] = Node(v.val,[])
                    stack.append(v)
                clones[u].neighbors.append(clones[v])
        return clones[node]
