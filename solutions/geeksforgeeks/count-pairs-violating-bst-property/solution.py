class Solution:
    def pairsViolatingBST(self, root):
        a,stack = [],[]
        while root or stack:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            a.append(root.data)
            root = root.right
        rank = {x:i for i,x in enumerate(sorted(a),1)}
        tree = [0]*(len(a)+1)
        ans = 0
        for x in reversed(a):
            i = rank[x]-1
            while i:
                ans += tree[i]
                i -= i&-i
            i = rank[x]
            while i<len(tree):
                tree[i] += 1
                i += i&-i
        return ans
