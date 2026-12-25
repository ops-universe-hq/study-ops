from typing import List

class TrieNode:
    def __init__(self):
        self.children = {}
        self.best_index = -1
        self.min_length = float('inf')

class Solution:
    def stringIndices(self, wordsContainer: List[str], wordsQuery: List[str]) -> List[int]:
        root = TrieNode()

        # Find the overall best (shortest length, then earliest index) in wordsContainer
        overall_best_idx = 0
        min_len = len(wordsContainer[0])
        for i in range(1, len(wordsContainer)):
            l = len(wordsContainer[i])
            if l < min_len:
                min_len = l
                overall_best_idx = i

        # Insert words in reverse order into the Trie
        for i, word in enumerate(wordsContainer):
            l = len(word)
            node = root
            # Update root's best if this word is better
            if l < node.min_length:
                node.min_length = l
                node.best_index = i

            for ch in reversed(word):
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
                if l < node.min_length:
                    node.min_length = l
                    node.best_index = i

        ans = []
        for query in wordsQuery:
            node = root
            last_valid_idx = root.best_index
            for ch in reversed(query):
                if ch in node.children:
                    node = node.children[ch]
                    last_valid_idx = node.best_index
                else:
                    break
            ans.append(last_valid_idx)

        return ans
