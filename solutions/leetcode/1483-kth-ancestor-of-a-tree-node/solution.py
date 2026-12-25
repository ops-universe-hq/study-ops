class TreeAncestor:
    def __init__(self, n, parent):
        self.up = [parent]
        for _ in range(1,n.bit_length()):
            p = self.up[-1]
            self.up.append([p[x] if x>=0 else -1 for x in p])

    def getKthAncestor(self, node, k):
        while k and node>=0:
            i = k.bit_length()-1
            if i>=len(self.up):
                return -1
            node = self.up[i][node]
            k -= 1<<i
        return node
