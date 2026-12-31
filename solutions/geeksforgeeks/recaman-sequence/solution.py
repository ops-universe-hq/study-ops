class Solution:
    def recamanSequence(self, n):
        out = [0]
        seen = {0}
        for i in range(1,n):
            x = out[-1]-i
            if x<=0 or x in seen:
                x = out[-1]+i
            out.append(x)
            seen.add(x)
        return out[:n]
