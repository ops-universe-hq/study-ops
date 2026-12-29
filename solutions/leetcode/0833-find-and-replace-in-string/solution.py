class Solution:
    def findReplaceString(self,s,indices,sources,targets):
        changes={}
        for i,a,b in zip(indices,sources,targets):
            if s.startswith(a,i): changes[i]=(len(a),b)
        out=[]
        i=0
        while i<len(s):
            size,text=changes.get(i,(1,s[i]))
            out.append(text)
            i+=size
        return ''.join(out)
