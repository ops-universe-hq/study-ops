class Solution:
    def finalStr(self, txt, pat):
        while pat in txt:
            txt = txt.replace(pat,'',1)
        return txt
