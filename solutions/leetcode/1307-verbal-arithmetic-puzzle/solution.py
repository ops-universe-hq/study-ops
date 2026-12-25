class Solution:
    def isSolvable(self, words, result):
        if max(map(len,words))>len(result):
            return False
        nonzero = {w[0] for w in words+[result] if len(w)>1}
        used = set()
        val = {}
        def dfs(col,i,total):
            if col>len(result):
                return total==0
            if i==len(words):
                carry,d = divmod(total,10)
                c = result[-col]
                if c in val:
                    return val[c]==d and dfs(col+1,0,carry)
                if d in used or not d and c in nonzero:
                    return False
                val[c] = d
                used.add(d)
                if dfs(col+1,0,carry):
                    return True
                used.remove(d)
                del val[c]
                return False
            if col>len(words[i]):
                return dfs(col,i+1,total)
            c = words[i][-col]
            if c in val:
                return dfs(col,i+1,total+val[c])
            for d in range(int(c in nonzero),10):
                if d not in used:
                    val[c] = d
                    used.add(d)
                    if dfs(col,i+1,total+d):
                        return True
                    used.remove(d)
                    del val[c]
            return False
        return dfs(1,0,0)
