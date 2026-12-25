class Solution:
    def validUtf8(self,data):
        need=0
        for x in data:
            if need:
                if x>>6!=2: return False
                need-=1
            elif x<128: continue
            elif x>>5==6: need=1
            elif x>>4==14: need=2
            elif x>>3==30: need=3
            else: return False
        return need==0
