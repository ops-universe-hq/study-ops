class Solution:
    def supersequences(self, words):
        from itertools import combinations
        chars = sorted(set(''.join(words)))
        ids = {c:i for i,c in enumerate(chars)}
        n = len(chars)
        adj = [0]*n
        for a,b in words:
            adj[ids[a]] |= 1<<ids[b]
        acyclic = [False]*(1<<n)
        acyclic[0] = True
        best = 0
        masks = [0]
        for mask in range(1,1<<n):
            bits = mask
            while bits:
                bit = bits&-bits
                if not adj[bit.bit_length()-1]&mask and acyclic[mask^bit]:
                    acyclic[mask] = True
                    size = mask.bit_count()
                    if size>best:
                        masks = []
                        best = size
                    if size==best:
                        masks.append(mask)
                    break
                bits ^= bit
        ans = []
        for mask in masks:
            row = [0]*26
            for j,c in enumerate(chars):
                row[ord(c)-97] = 2-(mask>>j&1)
            ans.append(row)
        return ans
