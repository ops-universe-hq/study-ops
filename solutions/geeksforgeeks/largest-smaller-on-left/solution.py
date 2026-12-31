class Solution:
    def prevSmaller(self, arr):
        tree = [-1]*(max(arr)+1)
        out = []
        for x in arr:
            i = x-1
            best = -1
            while i:
                best = max(best,tree[i])
                i -= i&-i
            out.append(best)
            i = x
            while i<len(tree):
                tree[i] = max(tree[i],x)
                i += i&-i
        return out
