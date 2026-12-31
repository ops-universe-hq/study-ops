class Solution:
    def queryOperations(self, s, queries):
        offset = 0
        out = []
        for op,v in queries:
            if op==1:
                offset += v
            else:
                out.append(s[(v-offset)%len(s)])
        return out
