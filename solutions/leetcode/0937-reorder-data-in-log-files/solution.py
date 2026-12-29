class Solution:
    def reorderLogFiles(self,logs):
        def key(s):
            name,text=s.split(' ',1)
            if text[0].isdigit(): return (1,)
            return (0,text,name)
        return sorted(logs,key=key)
