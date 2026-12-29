class Solution:
    def isEvenOddTree(self,root):
        level=[root]
        even=True
        while level:
            prev=0 if even else float('inf')
            for node in level:
                v=node.val
                if v%2!=even: return False
                if (even and v<=prev) or (not even and v>=prev): return False
                prev=v
            even=not even
            level=[c for x in level for c in (x.left,x.right) if c]
        return True
