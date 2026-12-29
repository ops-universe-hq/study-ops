class Solution:
    def findSubtreeSizes(self, parent, s):
        n = len(s)
        children = [[] for _ in s]
        for i in range(1,n):
            children[parent[i]].append(i)
        paths = [[] for _ in range(26)]
        stack = [(0,False)]
        size = [1]*n
        while stack:
            u,done = stack.pop()
            path = paths[ord(s[u])-97]
            if done:
                path.pop()
                if u:
                    p = path[-1] if path else parent[u]
                    size[p] += size[u]
            else:
                path.append(u)
                stack.append((u,True))
                stack.extend((v,False) for v in children[u])
        return size
