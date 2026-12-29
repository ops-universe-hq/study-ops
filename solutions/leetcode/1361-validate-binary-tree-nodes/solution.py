class Solution:
    def validateBinaryTreeNodes(self,n,leftChild,rightChild):
        roots=set(range(n))-set(leftChild)-set(rightChild)
        if len(roots)!=1: return False
        stack=list(roots)
        seen=set()
        while stack:
            i=stack.pop()
            if i in seen: return False
            seen.add(i)
            for j in (leftChild[i],rightChild[i]):
                if j!=-1: stack.append(j)
        return len(seen)==n
