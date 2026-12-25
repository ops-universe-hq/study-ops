class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = {}
        for word in words:
            node = root
            for ch in word: node = node.setdefault(ch, {})
            node['$'] = word
        m, n = len(board), len(board[0])
        found = []
        def dfs(r, c, node):
            ch = board[r][c]
            if ch not in node: return
            nxt = node[ch]
            word = nxt.pop('$', None)
            if word: found.append(word)
            board[r][c] = '#'
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                nr,nc=r+dr,c+dc
                if 0<=nr<m and 0<=nc<n and board[nr][nc]!='#': dfs(nr,nc,nxt)
            board[r][c] = ch
            if not nxt: node.pop(ch)
        for r in range(m):
            for c in range(n): dfs(r,c,root)
        return found
