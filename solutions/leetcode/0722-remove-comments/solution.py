class Solution:
    def removeComments(self,source):
        out=[]
        buf=[]
        block=False
        for line in source:
            i=0
            while i<len(line):
                pair=line[i:i+2]
                if block:
                    if pair=='*/':
                        block=False
                        i+=1
                elif pair=='//': break
                elif pair=='/*':
                    block=True
                    i+=1
                else: buf.append(line[i])
                i+=1
            if buf and not block:
                out.append(''.join(buf))
                buf=[]
        return out
