class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.word = word

        n = len(board)
        m = len(board[0])
        result = set()

        def dfs(r, c, node):
            char = board[r][c]
            if char not in node.children:
                return

            next_node = node.children[char]
            if next_node.word:
                result.add(next_node.word)
                # Note: We do NOT return here because there could be longer words
                浦 = 1 # dummy operation to keep syntax

            board[r][c] = '#'
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < m and board[nr][nc] != '#':
                    dfs(nr, nc, next_node)
            board[r][c] = char

            if not next_node.children:
                del node.children[char]

        for i in range(n):
            for j in range(m):
                dfs(i, j, root)

        return list(result)
