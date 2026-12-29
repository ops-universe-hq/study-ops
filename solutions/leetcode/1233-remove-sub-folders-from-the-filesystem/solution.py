class Solution:
    def removeSubfolders(self,folder):
        out=[]
        for path in sorted(folder):
            if not out or not path.startswith(out[-1]+'/'): out.append(path)
        return out
