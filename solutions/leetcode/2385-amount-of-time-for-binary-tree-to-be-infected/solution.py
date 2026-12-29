class Solution:
    def amountOfTime(self, root, start):
        from collections import defaultdict
        graph = defaultdict(list)
        stack = [root]
        while stack:
            node = stack.pop()
            for child in (node.left,node.right):
                if child:
                    graph[node.val].append(child.val)
                    graph[child.val].append(node.val)
                    stack.append(child)
        pending = [(start,None,0)]
        minutes = 0
        while pending:
            u,prev,d = pending.pop()
            minutes = max(minutes,d)
            for v in graph[u]:
                if v!=prev:
                    pending.append((v,u,d+1))
        return minutes
